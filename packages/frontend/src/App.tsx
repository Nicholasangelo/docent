import React, { useState, useEffect } from 'react';
import { MetArtwork, Department, AgentType } from './types';
import { apiService } from './services/api';
import PaintingCard from './components/PaintingCard';
import AgentModal from './components/AgentModal';
import styles from './styles/App.module.css';

const App: React.FC = () => {
  const [paintings, setPaintings] = useState<MetArtwork[]>([]);
  const [departments, setDepartments] = useState<Department[]>([]);
  const [selectedDepartment, setSelectedDepartment] = useState<number>(11); // European Paintings
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  
  // Modal state
  const [modalOpen, setModalOpen] = useState(false);
  const [selectedArtwork, setSelectedArtwork] = useState<MetArtwork | null>(null);
  const [selectedAgentType, setSelectedAgentType] = useState<AgentType>('curator');

  useEffect(() => {
    loadDepartments();
    loadPaintings(selectedDepartment);
  }, []);

  const loadDepartments = async () => {
    try {
      const response = await apiService.getDepartments();
      setDepartments(response.departments);
    } catch (err) {
      console.error('Failed to load departments:', err);
    }
  };

  const loadPaintings = async (departmentId: number) => {
    setIsLoading(true);
    setError(null);
    
    try {
      const response = await apiService.getPaintings(departmentId, 20, true);
      setPaintings(response.paintings);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load paintings');
    } finally {
      setIsLoading(false);
    }
  };

  const handleDepartmentChange = (e: React.ChangeEvent<HTMLSelectElement>) => {
    const departmentId = parseInt(e.target.value);
    setSelectedDepartment(departmentId);
    loadPaintings(departmentId);
  };

  const handleRefresh = () => {
    loadPaintings(selectedDepartment);
  };

  const handleAskAgent = (artworkId: number, agentType: AgentType) => {
    const artwork = paintings.find(p => p.objectID === artworkId);
    if (artwork) {
      setSelectedArtwork(artwork);
      setSelectedAgentType(agentType);
      setModalOpen(true);
    }
  };

  const handleCloseModal = () => {
    setModalOpen(false);
    setSelectedArtwork(null);
  };

  const selectedDepartmentName = departments.find(
    d => d.departmentId === selectedDepartment
  )?.displayName || 'Unknown Department';

  return (
    <div className={styles.app}>
      <header className={styles.header}>
        <div className={styles.headerContent}>
          <div>
            <h1 className={styles.title}>Docent AI</h1>
            <p className={styles.subtitle}>
              Explore art with expert AI curators and critics
            </p>
          </div>
        </div>
      </header>

      <main className={styles.main}>
        <div className={styles.controls}>
          <select
            className={styles.select}
            value={selectedDepartment}
            onChange={handleDepartmentChange}
            disabled={isLoading}
          >
            {departments.map(dept => (
              <option key={dept.departmentId} value={dept.departmentId}>
                {dept.displayName}
              </option>
            ))}
          </select>

          <button
            className={styles.button}
            onClick={handleRefresh}
            disabled={isLoading}
          >
            {isLoading ? 'Loading...' : 'Refresh Collection'}
          </button>
        </div>

        {error && (
          <div className={styles.error}>
            {error}
          </div>
        )}

        {isLoading && (
          <div className={styles.loading}>
            Loading paintings from {selectedDepartmentName}...
          </div>
        )}

        {!isLoading && paintings.length === 0 && !error && (
          <div className={styles.noResults}>
            No paintings found in {selectedDepartmentName}. 
            Try selecting a different department.
          </div>
        )}

        {!isLoading && paintings.length > 0 && (
          <div className={styles.grid}>
            {paintings.map(painting => (
              <PaintingCard
                key={painting.objectID}
                painting={painting}
                onAskAgent={handleAskAgent}
                isLoading={false}
              />
            ))}
          </div>
        )}
      </main>

      <AgentModal
        isOpen={modalOpen}
        onClose={handleCloseModal}
        artwork={selectedArtwork}
        agentType={selectedAgentType}
      />
    </div>
  );
};

export default App;
