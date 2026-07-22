<script>
  import { history, clearHistory } from '$lib/stores/history.js';

  function formatTime(timestamp) {
    if (!timestamp) return '';
    const date = new Date(timestamp);
    return date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  }
</script>

{#if $history && $history.length > 0}
  <div class="history-wrapper card animate-fade-in">
    <div class="history-header">
      <div class="header-title">
        <span class="icon">🕒</span>
        <h3 class="title">Recent Downloads</h3>
      </div>
      <button onclick={clearHistory} class="clear-btn" title="Clear download history">
        Clear All
      </button>
    </div>

    <div class="history-list">
      {#each $history as item}
        <div class="history-item">
          <div class="item-info">
            <span class="item-title" title={item.title}>{item.title}</span>
            <div class="item-meta">
              <span class="meta-badge">{item.quality}</span>
              <span class="meta-platform">{item.platform}</span>
              <span class="separator">•</span>
              <span class="meta-time">{formatTime(item.timestamp)}</span>
            </div>
          </div>
        </div>
      {/each}
    </div>
  </div>
{/if}

<style>
  .history-wrapper {
    padding: 1.25rem;
    margin-bottom: 1.25rem;
    border: 1.5px solid rgba(255, 255, 255, 0.08);
  }

  .history-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.85rem;
  }

  .header-title {
    display: flex;
    align-items: center;
    gap: 0.5rem;
  }

  .icon {
    font-size: 1rem;
  }

  .title {
    font-size: 0.9rem;
    font-weight: 700;
    color: var(--text-primary);
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }

  .clear-btn {
    background: transparent;
    border: none;
    color: var(--text-muted);
    font-size: 0.75rem;
    font-weight: 600;
    cursor: pointer;
    padding: 0.25rem 0.5rem;
    border-radius: 6px;
    transition: var(--transition-fast);
  }

  .clear-btn:hover {
    color: var(--error);
    background: var(--error-light);
  }

  .history-list {
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
  }

  .history-item {
    padding: 0.65rem 0.85rem;
    background: rgba(15, 23, 42, 0.5);
    border: 1px solid var(--border-color);
    border-radius: var(--border-radius-sm);
    display: flex;
    justify-content: space-between;
    align-items: center;
  }

  .item-info {
    display: flex;
    flex-direction: column;
    gap: 0.25rem;
    overflow: hidden;
  }

  .item-title {
    font-size: 0.82rem;
    font-weight: 600;
    color: var(--text-primary);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  .item-meta {
    display: flex;
    align-items: center;
    gap: 0.4rem;
    font-size: 0.72rem;
    color: var(--text-secondary);
  }

  .meta-badge {
    background: var(--accent-light);
    color: #818CF8;
    font-weight: 700;
    padding: 0.1rem 0.35rem;
    border-radius: 4px;
  }

  .meta-platform {
    text-transform: capitalize;
    color: var(--text-secondary);
  }

  .separator {
    color: var(--text-muted);
  }

  .meta-time {
    color: var(--text-muted);
  }
</style>
