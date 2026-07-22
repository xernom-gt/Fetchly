<script>
  /** @type {{ video: { title: string, thumbnail?: string, duration?: number, platform: string, author?: string } }} */
  let { video } = $props();

  function formatDuration(secs) {
    if (secs === undefined || secs === null || isNaN(secs)) return '';
    const h = Math.floor(secs / 3600);
    const m = Math.floor((secs % 3600) / 60);
    const s = secs % 60;

    const mStr = m.toString();
    const sStr = s.toString().padStart(2, '0');

    if (h > 0) {
      return `${h}:${mStr.padStart(2, '0')}:${sStr}`;
    }
    return `${mStr}:${sStr}`;
  }

  const platformColors = {
    youtube: { bg: 'linear-gradient(135deg, #FF0000 0%, #CC0000 100%)', text: '#FFFFFF', icon: '🔴', label: 'YouTube' },
    tiktok: { bg: 'linear-gradient(135deg, #00F2FE 0%, #4FACFE 100%)', text: '#0F172A', icon: '🎵', label: 'TikTok' },
    instagram: { bg: 'linear-gradient(45deg, #F09433 0%, #E6683C 25%, #DC2743 50%, #CC2366 75%, #BC1888 100%)', text: '#FFFFFF', icon: '📸', label: 'Instagram' }
  };

  const currentPlatform = $derived(platformColors[video.platform] || { bg: 'var(--accent-gradient)', text: '#FFFFFF', icon: '📹', label: video.platform });
</script>

<div class="video-preview card">
  <div class="thumbnail-wrapper">
    {#if video.thumbnail}
      <img 
        src={video.thumbnail} 
        alt={video.title} 
        loading="lazy" 
        class="thumbnail-img" 
      />
    {:else}
      <div class="thumbnail-placeholder">
        <span>🎬</span>
      </div>
    {/if}
    
    {#if video.duration}
      <span class="duration-tag">{formatDuration(video.duration)}</span>
    {/if}
  </div>

  <div class="info-wrapper">
    <div class="header-row">
      <span 
        class="platform-badge" 
        style:background={currentPlatform.bg} 
        style:color={currentPlatform.text}
      >
        {currentPlatform.icon} {currentPlatform.label}
      </span>
    </div>

    <h2 class="video-title" title={video.title}>{video.title}</h2>
    
    {#if video.author}
      <p class="video-author">By @{video.author}</p>
    {/if}
  </div>
</div>

<style>
  .video-preview {
    display: flex;
    gap: 1.15rem;
    padding: 1.25rem;
    align-items: center;
    margin-bottom: 1rem;
    border: 1.5px solid rgba(255, 255, 255, 0.1);
  }

  @media (max-width: 480px) {
    .video-preview {
      flex-direction: column;
      align-items: stretch;
    }
  }

  .thumbnail-wrapper {
    position: relative;
    width: 130px;
    height: 86px;
    border-radius: 12px;
    overflow: hidden;
    background: rgba(15, 23, 42, 0.8);
    flex-shrink: 0;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.4);
    border: 1px solid var(--border-color);
  }

  @media (max-width: 480px) {
    .thumbnail-wrapper {
      width: 100%;
      height: 190px;
    }
  }

  .thumbnail-img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.3s ease;
  }

  .video-preview:hover .thumbnail-img {
    transform: scale(1.04);
  }

  .thumbnail-placeholder {
    width: 100%;
    height: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 2rem;
  }

  .duration-tag {
    position: absolute;
    bottom: 6px;
    right: 6px;
    background: rgba(15, 23, 42, 0.85);
    backdrop-filter: blur(8px);
    color: #FFFFFF;
    padding: 0.2rem 0.5rem;
    font-size: 0.72rem;
    font-weight: 700;
    border-radius: 6px;
    letter-spacing: 0.3px;
    border: 1px solid rgba(255, 255, 255, 0.15);
  }

  .info-wrapper {
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 0.4rem;
    min-width: 0;
  }

  .header-row {
    display: flex;
    align-items: center;
  }

  .platform-badge {
    font-size: 0.68rem;
    font-weight: 800;
    padding: 0.25rem 0.6rem;
    border-radius: 6px;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
  }

  .video-title {
    font-size: 1rem;
    font-weight: 700;
    line-height: 1.35;
    color: var(--text-primary);
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  .video-author {
    font-size: 0.82rem;
    color: #818CF8;
    font-weight: 600;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }
</style>
