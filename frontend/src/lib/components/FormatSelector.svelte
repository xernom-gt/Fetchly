<script>
  /** @type {{ formats: Array<{ quality: string, format: string, filesize?: number, url: string }>, ondownload: (quality: string) => void }} */
  let { formats, ondownload } = $props();

  function formatFilesize(bytes) {
    if (bytes === undefined || bytes === null || isNaN(bytes) || bytes === 0) {
      return 'Unknown size';
    }
    const mb = bytes / (1024 * 1024);
    if (mb >= 1) {
      return `${mb.toFixed(1)} MB`;
    }
    const kb = bytes / 1024;
    return `${kb.toFixed(0)} KB`;
  }

  function getQualityBadge(quality) {
    const qNum = parseInt(quality.replace('p', '')) || 0;
    if (qNum >= 2160) return { label: '4K ULTRA', color: 'linear-gradient(135deg, #F59E0B 0%, #D97706 100%)' };
    if (qNum >= 1440) return { label: '2K QHD', color: 'linear-gradient(135deg, #8B5CF6 0%, #6D28D9 100%)' };
    if (qNum >= 1080) return { label: 'FULL HD', color: 'linear-gradient(135deg, #3B82F6 0%, #1D4ED8 100%)' };
    if (qNum >= 720) return { label: 'HD', color: 'linear-gradient(135deg, #10B981 0%, #047857 100%)' };
    return null;
  }
</script>

<div class="format-selector card">
  <div class="title-row">
    <h3 class="title">Available Resolutions</h3>
    <span class="unlocked-tag">✨ ALL UNLOCKED</span>
  </div>
  
  {#if formats && formats.length > 0}
    <div class="formats-list">
      {#each formats as fmt}
        {@const badge = getQualityBadge(fmt.quality)}
        <div class="format-item">
          <div class="format-info">
            <div class="quality-row">
              <span class="quality-text">{fmt.quality}</span>
              {#if badge}
                <span class="quality-badge" style:background={badge.color}>
                  {badge.label}
                </span>
              {/if}
            </div>
            <span class="file-details">
              <span class="format-ext">.{fmt.format}</span>
              <span class="separator">•</span>
              <span class="file-size">{formatFilesize(fmt.filesize)}</span>
            </span>
          </div>
          
          <a
            href={fmt.url}
            target="_blank"
            rel="noopener noreferrer"
            onclick={() => ondownload(fmt.quality)}
            class="download-btn btn-primary"
            title="Download video"
          >
            <span class="btn-icon">⬇️</span>
            <span class="btn-text">Download</span>
          </a>
        </div>
      {/each}
    </div>
  {:else}
    <p class="no-formats">No formats found. Try again or check the link.</p>
  {/if}
</div>

<style>
  .format-selector {
    padding: 1.35rem;
    margin-bottom: 1rem;
    border: 1.5px solid rgba(255, 255, 255, 0.1);
  }

  .title-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1rem;
  }

  .title {
    font-size: 0.92rem;
    font-weight: 800;
    color: var(--text-primary);
    text-transform: uppercase;
    letter-spacing: 0.6px;
  }

  .unlocked-tag {
    font-size: 0.68rem;
    font-weight: 700;
    color: #10B981;
    background: rgba(16, 185, 129, 0.15);
    border: 1px solid rgba(16, 185, 129, 0.3);
    padding: 0.2rem 0.55rem;
    border-radius: 9999px;
  }

  .formats-list {
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
  }

  .format-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.85rem 1.15rem;
    background: rgba(15, 23, 42, 0.6);
    border: 1px solid var(--border-color);
    border-radius: var(--border-radius-sm);
    transition: var(--transition-fast);
  }

  .format-item:hover {
    border-color: rgba(99, 102, 241, 0.4);
    background: rgba(99, 102, 241, 0.08);
    transform: translateX(2px);
  }

  .format-info {
    display: flex;
    flex-direction: column;
    gap: 0.25rem;
  }

  .quality-row {
    display: flex;
    align-items: center;
    gap: 0.5rem;
  }

  .quality-text {
    font-size: 1.05rem;
    font-weight: 800;
    color: var(--text-primary);
  }

  .quality-badge {
    font-size: 0.62rem;
    font-weight: 800;
    color: #FFFFFF;
    padding: 0.15rem 0.45rem;
    border-radius: 4px;
    letter-spacing: 0.4px;
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.3);
  }

  .file-details {
    display: flex;
    align-items: center;
    font-size: 0.78rem;
    color: var(--text-secondary);
    font-weight: 500;
  }

  .format-ext {
    text-transform: uppercase;
    color: #818CF8;
    font-weight: 700;
  }

  .separator {
    margin: 0 0.35rem;
    color: var(--text-muted);
  }

  .download-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.6rem 1rem;
    font-size: 0.88rem;
    font-weight: 700;
    text-decoration: none;
    border-radius: var(--border-radius-sm);
  }

  .btn-icon {
    font-size: 0.95rem;
  }

  .no-formats {
    text-align: center;
    color: var(--text-secondary);
    padding: 1rem 0;
    font-size: 0.9rem;
  }
</style>
