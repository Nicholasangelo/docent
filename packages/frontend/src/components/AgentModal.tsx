import React, { useState, useEffect } from 'react';
import { MetArtwork, AgentType, AgentResponse } from '../types';
import { apiService } from '../services/api';
import styles from '../styles/AgentModal.module.css';

interface AgentModalProps {
  isOpen: boolean;
  onClose: () => void;
  artwork: MetArtwork | null;
  agentType: AgentType;
}

const AgentModal: React.FC<AgentModalProps> = ({ 
  isOpen, 
  onClose, 
  artwork, 
  agentType 
}) => {
  const [question, setQuestion] = useState('');
  const [response, setResponse] = useState<AgentResponse | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (isOpen && artwork) {
      // Set a default question based on agent type
      const defaultQuestion = agentType === 'curator' 
        ? 'What makes this artwork significant for a museum collection? How would you display it in an exhibition?'
        : 'What are the key aesthetic and cultural elements that make this artwork important? How does it reflect its historical period?';
      
      setQuestion(defaultQuestion);
      setResponse(null);
      setError(null);
    }
  }, [isOpen, artwork, agentType]);

  const handleAskAgent = async () => {
    if (!artwork || !question.trim()) return;

    setIsLoading(true);
    setError(null);

    try {
      const agentResponse = await apiService.askAgent({
        artwork_id: artwork.objectID,
        question: question.trim(),
        agent_type: agentType
      });

      setResponse(agentResponse);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to get response from agent');
    } finally {
      setIsLoading(false);
    }
  };

  const handleOverlayClick = (e: React.MouseEvent) => {
    if (e.target === e.currentTarget) {
      onClose();
    }
  };

  const formatResponseContent = (responseData: any) => {
    if (typeof responseData === 'string') {
      return responseData;
    }

    // Handle structured response from curator/critic agents
    if (typeof responseData === 'object') {
      let content = '';
      
      if (responseData.curatorial_statement) {
        content += `<h4>Curatorial Statement</h4><p>${responseData.curatorial_statement}</p>`;
      }
      
      if (responseData.critical_assessment) {
        content += `<h4>Critical Assessment</h4><p>${responseData.critical_assessment}</p>`;
      }
      
      if (responseData.aesthetic_analysis) {
        content += `<h4>Aesthetic Analysis</h4>`;
        if (responseData.aesthetic_analysis.formal_elements) {
          content += `<p><strong>Formal Elements:</strong> ${responseData.aesthetic_analysis.formal_elements}</p>`;
        }
        if (responseData.aesthetic_analysis.artistic_innovation) {
          content += `<p><strong>Artistic Innovation:</strong> ${responseData.aesthetic_analysis.artistic_innovation}</p>`;
        }
      }
      
      if (responseData.cultural_interpretation) {
        content += `<h4>Cultural Interpretation</h4>`;
        if (responseData.cultural_interpretation.cultural_context) {
          content += `<p>${responseData.cultural_interpretation.cultural_context}</p>`;
        }
      }
      
      if (responseData.exhibition_plan) {
        content += `<h4>Exhibition Recommendations</h4>`;
        if (responseData.exhibition_plan.concept) {
          content += `<p><strong>Concept:</strong> ${responseData.exhibition_plan.concept}</p>`;
        }
        if (responseData.exhibition_plan.sections) {
          content += `<p><strong>Sections:</strong> ${responseData.exhibition_plan.sections.join(', ')}</p>`;
        }
      }
      
      return content || JSON.stringify(responseData, null, 2);
    }

    return String(responseData);
  };

  if (!isOpen || !artwork) return null;

  return (
    <div className={styles.overlay} onClick={handleOverlayClick}>
      <div className={styles.modal}>
        <div className={styles.header}>
          <button className={styles.closeButton} onClick={onClose}>
            ×
          </button>
          
          <div className={styles.agentInfo}>
            <div className={`${styles.agentAvatar} ${
              agentType === 'curator' ? styles.curatorAvatar : styles.criticAvatar
            }`}>
              {agentType === 'curator' ? '🎨' : '📝'}
            </div>
            <div className={styles.agentDetails}>
              <h2>{agentType === 'curator' ? 'Art Curator' : 'Art Critic'}</h2>
              <p>
                {agentType === 'curator' 
                  ? 'Expert in curation, exhibition planning, and cultural context'
                  : 'Expert in aesthetic analysis, critical interpretation, and cultural commentary'
                }
              </p>
            </div>
          </div>

          <div className={styles.artworkInfo}>
            {artwork.primaryImageSmall && (
              <img 
                src={artwork.primaryImageSmall} 
                alt={artwork.title}
                className={styles.artworkImage}
              />
            )}
            <div className={styles.artworkDetails}>
              <h3>{artwork.title}</h3>
              <p>{artwork.artistDisplayName}</p>
              <p>{artwork.objectDate}</p>
            </div>
          </div>
        </div>

        <div className={styles.content}>
          {!response && !isLoading && (
            <div className={styles.questionSection}>
              <label className={styles.questionLabel}>
                Ask the {agentType}:
              </label>
              <textarea
                className={styles.questionInput}
                value={question}
                onChange={(e) => setQuestion(e.target.value)}
                placeholder={`What would you like to know about this artwork from a ${agentType}'s perspective?`}
              />
            </div>
          )}

          {isLoading && (
            <div className={styles.loading}>
              <div className={styles.loadingSpinner}></div>
              <p>The {agentType} is analyzing the artwork...</p>
            </div>
          )}

          {error && (
            <div className={styles.error}>
              <p>Error: {error}</p>
            </div>
          )}

          {response && (
            <>
              <div className={styles.questionSection}>
                <span className={styles.questionLabel}>Question:</span>
                <div className={styles.question}>{response.question}</div>
              </div>

              <div className={styles.responseSection}>
                <h3>{response.agent_name} Response:</h3>
                <div 
                  className={styles.responseContent}
                  dangerouslySetInnerHTML={{ 
                    __html: formatResponseContent(response.response) 
                  }}
                />
              </div>
            </>
          )}
        </div>

        {!response && !isLoading && (
          <div className={styles.footer}>
            <button 
              className={styles.askButton}
              onClick={handleAskAgent}
              disabled={!question.trim()}
            >
              Ask {agentType === 'curator' ? 'Curator' : 'Critic'}
            </button>
          </div>
        )}
      </div>
    </div>
  );
};

export default AgentModal;
