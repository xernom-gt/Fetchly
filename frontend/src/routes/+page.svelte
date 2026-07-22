<script>
  import SearchBar from '$lib/components/SearchBar.svelte';
  import VideoPreview from '$lib/components/VideoPreview.svelte';
  import FormatSelector from '$lib/components/FormatSelector.svelte';
  import DownloadHistory from '$lib/components/DownloadHistory.svelte';

  import { extractVideo } from '$lib/api/client.js';
  import { addToHistory } from '$lib/stores/history.js';

  // Application States: 'idle' | 'loading' | 'success' | 'error'
  let state = $state('idle');
  let errorMsg = $state('');
  let videoData = $state(null);

  async function handleExtract(url) {
    state = 'loading';
    errorMsg = '';
    videoData = null;

    try {
      const response = await extractVideo(url);
      if (response.success && response.data) {
        videoData = response.data;
        state = 'success';
      } else {
        throw { detail: 'No video data returned.' };
      }
    } catch (err) {
      state = 'error';
      errorMsg = err.detail || err.error || 'Failed to extract video. Please check the URL and try again.';
      console.error('Extraction handler error: ', err);
    }
  }

  function handleDownloadRegistered(quality) {
    if (videoData) {
      addToHistory(videoData, quality);
    }
  }
</script>

<div class="container">
  <div class="hero-section">
    <div class="hero-badge">
      <span>✨ 4K ULTRA HD ENABLED</span>
    </div>
    <h2 class="headline">Paste. Pick. <span class="text-gradient">Download.</span></h2>
    <p class="subheadline">Save videos from TikTok, Instagram Reels, and YouTube in 4K Ultra HD without watermarks.</p>
    
    <div class="supported-platforms">
      <span class="platform-chip tiktok">🎵 TikTok</span>
      <span class="platform-chip instagram">📸 Instagram</span>
      <span class="platform-chip youtube">🔴 YouTube 4K</span>
    </div>
  </div>

  <div class="search-container card">
    <SearchBar onsubmit={handleExtract} disabled={state === 'loading'} />
  </div>

  <!-- Loading State (Skeleton Loaders) -->
  {#if state === 'loading'}
    <div class="skeleton-wrapper card">
      <div class="skeleton-preview">
        <div class="skeleton thumbnail-skeleton"></div>
        <div class="skeleton-info">
          <div class="skeleton skeleton-title"></div>
          <div class="skeleton skeleton-text" style="width: 60%"></div>
          <div class="skeleton skeleton-text" style="width: 40%"></div>
        </div>
      </div>
      <div class="skeleton-divider"></div>
      <div class="skeleton-formats">
        <div class="skeleton skeleton-rect" style="margin-bottom: 0.6rem"></div>
        <div class="skeleton skeleton-rect"></div>
      </div>
    </div>
  {/if}

  <!-- Success State -->
  {#if state === 'success' && videoData}
    <div class="results-wrapper animate-fade-in">
      <VideoPreview video={videoData} />
      <FormatSelector 
        formats={videoData.formats} 
        ondownload={handleDownloadRegistered} 
      />
    </div>
  {/if}

  <!-- Error State -->
  {#if state === 'error'}
    <div class="error-wrapper card animate-fade-in">
      <span class="error-icon">⚠️</span>
      <div class="error-content">
        <h3 class="error-title">Unable to Download</h3>
        <p class="error-desc">{errorMsg}</p>
      </div>
    </div>
  {/if}

  <!-- Persistent Local Download History -->
  <DownloadHistory />
  
  <div class="features-info">
    <div class="feature-item">
      <span class="feature-emoji">⚡</span>
      <div>
        <p class="feature-title">Direct Server Proxy</p>
        <p class="feature-desc">Bypasses hotlinking blocks with universal H.264 MP4 output.</p>
      </div>
    </div>
    <div class="feature-item">
      <span class="feature-emoji">📱</span>
      <div>
        <p class="feature-title">Ultra Lightweight</p>
        <p class="feature-desc">Optimized SvelteKit architecture designed to load under 1 second.</p>
      </div>
    </div>
  </div>
</div>

<style>
  .hero-section {
    text-align: center;
    margin-bottom: 1.75rem;
    padding: 0.5rem 0;
  }

  .hero-badge {
    display: inline-flex;
    align-items: center;
    background: rgba(99, 102, 241, 0.12);
    border: 1px solid rgba(99, 102, 241, 0.3);
    color: #A5B4FC;
    padding: 0.35rem 0.85rem;
    border-radius: 9999px;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.5px;
    margin-bottom: 1rem;
    box-shadow: 0 0 20px rgba(99, 102, 241, 0.2);
  }

  .headline {
    font-size: 2.1rem;
    font-weight: 800;
    letter-spacing: -1px;
    color: var(--text-primary);
    margin-bottom: 0.45rem;
    line-height: 1.25;
  }

  .subheadline {
    font-size: 0.95rem;
    color: var(--text-secondary);
    max-width: 440px;
    margin: 0 auto 1.25rem;
    line-height: 1.45;
  }

  .supported-platforms {
    display: flex;
    justify-content: center;
    gap: 0.5rem;
    flex-wrap: wrap;
  }

  .platform-chip {
    font-size: 0.75rem;
    font-weight: 700;
    padding: 0.3rem 0.7rem;
    border-radius: 8px;
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid var(--border-color);
    color: var(--text-secondary);
  }

  .search-container {
    margin-bottom: 1.25rem;
    border: 1.5px solid rgba(255, 255, 255, 0.12);
    box-shadow: var(--shadow-glow);
  }

  /* Skeleton Loading Styles */
  .skeleton-wrapper {
    padding: 1.35rem;
    margin-bottom: 1.25rem;
  }

  .skeleton-preview {
    display: flex;
    gap: 1rem;
    align-items: center;
    margin-bottom: 1rem;
  }

  @media (max-width: 480px) {
    .skeleton-preview {
      flex-direction: column;
      align-items: stretch;
    }
  }

  .thumbnail-skeleton {
    width: 130px;
    height: 86px;
    border-radius: 12px;
    flex-shrink: 0;
  }

  @media (max-width: 480px) {
    .thumbnail-skeleton {
      width: 100%;
      height: 190px;
    }
  }

  .skeleton-info {
    flex: 1;
  }

  .skeleton-divider {
    height: 1px;
    background: var(--border-color);
    margin: 1rem 0;
  }

  /* Error Styles */
  .error-wrapper {
    display: flex;
    gap: 0.85rem;
    background: var(--error-light);
    border: 1.5px solid rgba(239, 68, 68, 0.3);
    padding: 1.25rem;
    margin-bottom: 1.25rem;
    align-items: flex-start;
  }

  .error-icon {
    font-size: 1.6rem;
    line-height: 1;
  }

  .error-content {
    display: flex;
    flex-direction: column;
    gap: 0.2rem;
  }

  .error-title {
    font-size: 0.92rem;
    font-weight: 700;
    color: #FCA5A5;
  }

  .error-desc {
    font-size: 0.85rem;
    color: #F87171;
    line-height: 1.4;
  }

  /* Micro-animations */
  .animate-fade-in {
    transition: opacity 0.25s ease-out;
  }

  /* Feature Info Section */
  .features-info {
    display: flex;
    flex-direction: column;
    gap: 1rem;
    margin-top: 2rem;
    border-top: 1px solid var(--border-color);
    padding-top: 1.5rem;
  }

  .feature-item {
    display: flex;
    gap: 0.85rem;
    align-items: flex-start;
  }

  .feature-emoji {
    font-size: 1.2rem;
    background: rgba(255, 255, 255, 0.05);
    width: 40px;
    height: 40px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 12px;
    flex-shrink: 0;
    border: 1px solid var(--border-color);
  }

  .feature-title {
    font-size: 0.88rem;
    font-weight: 700;
    color: var(--text-primary);
  }

  .feature-desc {
    font-size: 0.78rem;
    color: var(--text-secondary);
    line-height: 1.4;
  }
</style>
