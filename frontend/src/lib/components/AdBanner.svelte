<script>
  // Mock premium promotion ad banner, which fits the aesthetic perfectly
  // and will be replaced with real Google AdSense scripts in Phase 4.
  let { isPremium = false } = $props();
</script>

{#if !isPremium}
  <div class="ad-banner">
    <div class="ad-container">
      <span class="ad-badge">Sponsored</span>
      <div class="ad-content">
        <span class="ad-icon">👑</span>
        <div class="ad-text-wrapper">
          <p class="ad-title">Upgrade to Fetchly Premium</p>
          <p class="ad-desc">Ad-free experience, up to 4K resolution downloads, and fast extraction. Start 7 days free trial.</p>
        </div>
        <button class="ad-action-btn">Upgrade</button>
      </div>
    </div>
  </div>
{/if}

<style>
  .ad-banner {
    width: 100%;
    margin: 1.5rem 0;
    position: relative;
  }

  .ad-container {
    background: linear-gradient(135deg, #F0F7FF 0%, #E2EFCB 100%);
    border: 1px dashed rgba(74, 144, 217, 0.4);
    border-radius: var(--border-radius);
    padding: 1.25rem 1rem 1rem 1rem;
    position: relative;
    display: flex;
    flex-direction: column;
    box-shadow: var(--shadow-sm);
  }

  .ad-badge {
    position: absolute;
    top: 4px;
    left: 8px;
    font-size: 0.6rem;
    font-weight: 700;
    color: var(--text-secondary);
    text-transform: uppercase;
    letter-spacing: 0.5px;
    opacity: 0.6;
  }

  .ad-content {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    width: 100%;
  }

  @media (max-width: 480px) {
    .ad-content {
      flex-direction: column;
      text-align: center;
      gap: 0.5rem;
    }
  }

  .ad-icon {
    font-size: 1.75rem;
    background: #FFFFFF;
    width: 45px;
    height: 45px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 50%;
    box-shadow: var(--shadow-sm);
    flex-shrink: 0;
  }

  .ad-text-wrapper {
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 0.15rem;
  }

  .ad-title {
    font-size: 0.85rem;
    font-weight: 700;
    color: var(--text-primary);
  }

  .ad-desc {
    font-size: 0.75rem;
    color: var(--text-secondary);
    line-height: 1.3;
  }

  .ad-action-btn {
    background: var(--text-primary);
    color: #FFFFFF;
    border: none;
    border-radius: 8px;
    padding: 0.45rem 0.85rem;
    font-size: 0.8rem;
    font-weight: 600;
    cursor: pointer;
    transition: var(--transition-fast);
    box-shadow: var(--shadow-sm);
    flex-shrink: 0;
  }

  .ad-action-btn:hover {
    background: #000000;
    transform: translateY(-1px);
  }

  .ad-action-btn:active {
    transform: translateY(0);
  }
</style>
