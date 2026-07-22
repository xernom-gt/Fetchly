<script>
  /** @type {{ onsubmit: (url: string) => void, disabled?: boolean }} */
  let { onsubmit, disabled = false } = $props();
  let url = $state('');

  function handleSubmit(e) {
    if (e) e.preventDefault();
    if (url.trim() && !disabled) {
      onsubmit(url.trim());
    }
  }

  async function handlePaste() {
    try {
      const text = await navigator.clipboard.readText();
      if (text.trim()) {
        url = text.trim();
        handleSubmit();
      }
    } catch (err) {
      console.warn('Failed to read clipboard: ', err);
    }
  }

  function handleInputPaste() {
    setTimeout(() => {
      handleSubmit();
    }, 50);
  }
</script>

<form onsubmit={handleSubmit} class="search-form">
  <div class="input-wrapper">
    <span class="link-icon">⚡</span>
    <input
      type="url"
      bind:value={url}
      onpaste={handleInputPaste}
      placeholder="Paste TikTok, Instagram, or YouTube link..."
      required
      {disabled}
      class="url-input"
    />
    {#if url}
      <button 
        type="button" 
        onclick={() => url = ''} 
        class="clear-btn" 
        title="Clear input"
        {disabled}
      >
        ✕
      </button>
    {/if}
    <button
      type="button"
      onclick={handlePaste}
      class="paste-btn"
      title="Paste from clipboard"
      {disabled}
    >
      📋 Paste
    </button>
  </div>
  
  <button type="submit" class="submit-btn btn-primary" {disabled}>
    {#if disabled}
      <span class="spinner"></span>
      <span>Extracting Metadata...</span>
    {:else}
      <span>Get Downloads</span>
      <span class="btn-arrow">→</span>
    {/if}
  </button>
</form>

<style>
  .search-form {
    display: flex;
    flex-direction: column;
    gap: 0.85rem;
    width: 100%;
  }

  .input-wrapper {
    position: relative;
    display: flex;
    align-items: center;
    background: var(--bg-input);
    border: 1.5px solid var(--border-color);
    border-radius: var(--border-radius);
    padding: 0.35rem 0.6rem 0.35rem 1rem;
    transition: var(--transition-fast);
    box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.2);
  }

  .input-wrapper:focus-within {
    border-color: var(--accent);
    box-shadow: 0 0 0 3px var(--accent-light), var(--shadow-glow);
    background: rgba(15, 23, 42, 0.85);
  }

  .link-icon {
    font-size: 1.1rem;
    color: #818CF8;
    margin-right: 0.6rem;
  }

  .url-input {
    flex: 1;
    border: none;
    outline: none;
    padding: 0.75rem 0.25rem;
    font-size: 0.95rem;
    background: transparent;
    color: var(--text-primary);
  }

  .url-input::placeholder {
    color: var(--text-muted);
    font-size: 0.88rem;
  }

  .clear-btn {
    background: transparent;
    border: none;
    color: var(--text-muted);
    font-size: 0.85rem;
    cursor: pointer;
    padding: 0.5rem;
    margin-right: 0.35rem;
    transition: var(--transition-fast);
    border-radius: 50%;
    width: 28px;
    height: 28px;
    display: flex;
    align-items: center;
    justify-content: center;
  }

  .clear-btn:hover {
    background: rgba(255, 255, 255, 0.1);
    color: var(--text-primary);
  }

  .paste-btn {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid var(--border-color);
    color: var(--text-primary);
    padding: 0.55rem 0.85rem;
    border-radius: calc(var(--border-radius) - 6px);
    font-size: 0.82rem;
    font-weight: 600;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 0.35rem;
    transition: var(--transition-fast);
  }

  .paste-btn:hover {
    background: var(--accent-light);
    border-color: rgba(99, 102, 241, 0.4);
    color: #818CF8;
  }

  .submit-btn {
    padding: 0.95rem 1.25rem;
    font-size: 1rem;
    font-weight: 700;
    letter-spacing: 0.3px;
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 0.6rem;
    border-radius: var(--border-radius);
  }

  .btn-arrow {
    font-size: 1.1rem;
    transition: transform 0.2s ease;
  }

  .submit-btn:hover .btn-arrow {
    transform: translateX(4px);
  }

  .submit-btn:disabled {
    opacity: 0.75;
    cursor: not-allowed;
    box-shadow: none;
  }

  @keyframes spin {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
  }

  .spinner {
    width: 18px;
    height: 18px;
    border: 2px solid rgba(255, 255, 255, 0.3);
    border-top-color: #FFFFFF;
    border-radius: 50%;
    animation: spin 0.8s linear infinite;
  }
</style>
