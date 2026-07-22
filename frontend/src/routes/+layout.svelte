<script>
  import '../app.css';

  let { children } = $props();
</script>

<svelte:head>
  <title>Fetchly — Personal Video Downloader</title>
  <meta name="description" content="Paste link TikTok, Instagram, or YouTube and download at various resolutions instantly." />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  
  <!-- Favicon & PWA -->
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <link rel="manifest" href="/manifest.json" />
  <meta name="theme-color" content="#0F172A" />
  
  <!-- Open Graph / Facebook -->
  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://fetchly.com/" />
  <meta property="og:title" content="Fetchly — Personal Video Downloader" />
  <meta property="og:description" content="Paste link TikTok, Instagram, or YouTube and download at various resolutions instantly." />
  <meta property="og:image" content="/favicon.svg" />
  
  <!-- Twitter -->
  <meta property="twitter:card" content="summary" />
  <meta property="twitter:url" content="https://fetchly.com/" />
  <meta property="twitter:title" content="Fetchly — Personal Video Downloader" />
  <meta property="twitter:description" content="Paste link TikTok, Instagram, or YouTube and download at various resolutions instantly." />
  <meta property="twitter:image" content="/favicon.svg" />
</svelte:head>

<div class="app-layout">
  <header class="app-header">
    <div class="header-container">
      <div class="logo">
        <div class="logo-icon-wrapper">
          <span class="logo-icon">⚡</span>
        </div>
        <h1 class="logo-text">Fetchly</h1>
      </div>
      <span class="badge">PRO PORTFOLIO</span>
    </div>
  </header>

  <main class="app-content">
    {@render children()}
  </main>

  <footer class="app-footer">
    <div class="footer-container">
      <p class="footer-copy">© 2026 Fetchly. Handcrafted for maximum performance & quality.</p>
      <p class="disclaimer">Personal Portfolio Showcase • Direct Proxy Download</p>
    </div>
  </footer>
</div>

<style>
  .app-layout {
    display: flex;
    flex-direction: column;
    min-height: 100vh;
  }

  .app-header {
    background: rgba(15, 23, 42, 0.75);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border-bottom: 1px solid var(--border-color);
    position: sticky;
    top: 0;
    z-index: 100;
  }

  .header-container {
    max-width: 560px;
    margin: 0 auto;
    padding: 0.85rem 1.25rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }

  .logo {
    display: flex;
    align-items: center;
    gap: 0.65rem;
  }

  .logo-icon-wrapper {
    width: 34px;
    height: 34px;
    background: var(--accent-gradient);
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 0 15px var(--accent-glow);
  }

  .logo-icon {
    font-size: 1.1rem;
  }

  .logo-text {
    font-size: 1.25rem;
    font-weight: 800;
    letter-spacing: -0.5px;
    color: var(--text-primary);
  }

  .badge {
    font-size: 0.68rem;
    font-weight: 700;
    background: var(--accent-light);
    color: #818CF8;
    border: 1px solid rgba(99, 102, 241, 0.3);
    padding: 0.2rem 0.6rem;
    border-radius: 9999px;
    letter-spacing: 0.5px;
  }

  .app-content {
    flex: 1;
  }

  .app-footer {
    border-top: 1px solid var(--border-color);
    padding: 1.75rem 1.25rem;
    text-align: center;
    color: var(--text-secondary);
    font-size: 0.8rem;
    background: rgba(15, 23, 42, 0.4);
  }

  .footer-container {
    max-width: 560px;
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 0.35rem;
  }

  .footer-copy {
    color: var(--text-secondary);
    font-weight: 500;
  }

  .disclaimer {
    color: var(--text-muted);
    font-size: 0.72rem;
  }
</style>
