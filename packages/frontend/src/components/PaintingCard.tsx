import React, { useState } from 'react';
import { MetArtwork, AgentType } from '../types';
import styles from '../styles/PaintingCard.module.css';

interface PaintingCardProps {
  painting: MetArtwork;
  onAskAgent: (artworkId: number, agentType: AgentType) => void;
  isLoading?: boolean;
}

const PaintingCard: React.FC<PaintingCardProps> = ({ 
  painting, 
  onAskAgent, 
  isLoading = false 
}) => {
  const [imageLoaded, setImageLoaded] = useState(false);
  const [imageError, setImageError] = useState(false);

  const handleImageLoad = () => {
    setImageLoaded(true);
  };

  const handleImageError = () => {
    setImageError(true);
  };

  const handleAskCurator = () => {
    onAskAgent(painting.objectID, 'curator');
  };

  const handleAskCritic = () => {
    onAskAgent(painting.objectID, 'critic');
  };

  const formatDate = (date: string) => {
    if (!date) return 'Unknown';
    return date.length > 20 ? `${date.substring(0, 20)}...` : date;
  };

  const formatDimensions = (dimensions: string) => {
    if (!dimensions) return 'Unknown';
    return dimensions.length > 25 ? `${dimensions.substring(0, 25)}...` : dimensions;
  };

  return (
    <div className={styles.card}>
      <div className={styles.imageContainer}>
        {!imageLoaded && !imageError && (
          <div className={styles.loading}>Loading image...</div>
        )}
        
        {imageError && (
          <div className={styles.error}>
            Image not available
          </div>
        )}
        
        {painting.primaryImageSmall && !imageError && (
          <>
            <img
              src={painting.primaryImageSmall}
              alt={painting.title}
              className={styles.image}
              onLoad={handleImageLoad}
              onError={handleImageError}
              style={{ display: imageLoaded ? 'block' : 'none' }}
            />
            <div className={styles.imageOverlay} />
          </>
        )}
        
        {painting.isPublicDomain && (
          <div className={styles.publicDomainBadge}>
            Public Domain
          </div>
        )}
      </div>

      <div className={styles.content}>
        <h3 className={styles.title}>{painting.title || 'Untitled'}</h3>
        <p className={styles.artist}>
          {painting.artistDisplayName || 'Unknown Artist'}
        </p>

        <div className={styles.details}>
          <div className={styles.detail}>
            <span className={styles.detailLabel}>Date:</span>
            <span className={styles.detailValue}>
              {formatDate(painting.objectDate)}
            </span>
          </div>
          
          <div className={styles.detail}>
            <span className={styles.detailLabel}>Medium:</span>
            <span className={styles.detailValue}>
              {painting.medium || 'Unknown'}
            </span>
          </div>
          
          <div className={styles.detail}>
            <span className={styles.detailLabel}>Dimensions:</span>
            <span className={styles.detailValue}>
              {formatDimensions(painting.dimensions)}
            </span>
          </div>
          
          {painting.culture && (
            <div className={styles.detail}>
              <span className={styles.detailLabel}>Culture:</span>
              <span className={styles.detailValue}>{painting.culture}</span>
            </div>
          )}
        </div>
      </div>

      <div className={styles.actions}>
        <button
          className={`${styles.actionButton} ${styles.curatorButton}`}
          onClick={handleAskCurator}
          disabled={isLoading}
        >
          Ask Curator
        </button>
        
        <button
          className={`${styles.actionButton} ${styles.criticButton}`}
          onClick={handleAskCritic}
          disabled={isLoading}
        >
          Ask Critic
        </button>
      </div>
    </div>
  );
};

export default PaintingCard;
