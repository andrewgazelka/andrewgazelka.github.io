<script lang="ts">
  /**
   * Site navigation. Always fixed at the top. Over a dark cover it is transparent with light
   * text; once `solid` it frosts over the page and, on paper pages, shows the paper title,
   * current section and reading progress.
   */
  let {
    solid = true,
    title,
    section,
    progress
  }: { solid?: boolean; title?: string; section?: string; progress?: number } = $props();
</script>

<header class="nav" class:solid class:clear={!solid}>
  <div class="nav-inner">
    <a class="brand" href="/">Andrew Gazelka</a>
    {#if title && solid}
      <span class="crumb" aria-hidden="true">/</span>
      <a class="crumb-title" href="#top">{title}</a>
    {/if}
    <span class="spacer"></span>
    {#if section && solid}
      <span class="nav-section">{section}</span>
    {:else}
      <nav class="nav-links" aria-label="Site">
        <a href="/#papers">Papers</a>
        <a href="https://github.com/andrewgazelka">GitHub</a>
        <a href="https://x.com/andrewgazelka">X</a>
      </nav>
    {/if}
  </div>
  {#if progress !== undefined}
    <div class="nav-progress" class:show={solid} style:transform="scaleX({progress})"></div>
  {/if}
</header>

<style>
  .nav {
    position: fixed;
    inset: 0 0 auto 0;
    z-index: 50;
    border-bottom: 1px solid transparent;
    transition: background 240ms ease, border-color 240ms ease, color 240ms ease;
  }
  .nav.solid {
    background: color-mix(in oklab, var(--bg) 84%, transparent);
    backdrop-filter: blur(14px) saturate(1.5);
    -webkit-backdrop-filter: blur(14px) saturate(1.5);
    border-bottom-color: var(--rule);
    color: var(--fg);
  }
  .nav.clear {
    color: rgba(243, 239, 230, 0.92);
  }
  .nav-inner {
    display: flex;
    align-items: baseline;
    gap: 0.7rem;
    width: min(62rem, 100% - 3rem);
    margin: 0 auto;
    padding: 0.85rem 0 0.8rem;
    font-size: 0.8rem;
    font-variant-numeric: lining-nums;
    white-space: nowrap;
  }
  a {
    text-decoration: none;
    color: inherit;
  }
  .brand {
    font-weight: 650;
    letter-spacing: 0.005em;
  }
  .crumb {
    opacity: 0.35;
  }
  .crumb-title {
    opacity: 0.8;
    overflow: hidden;
    text-overflow: ellipsis;
    min-width: 0;
  }
  .crumb-title:hover,
  .nav-links a:hover {
    opacity: 1;
  }
  .spacer {
    flex: 1;
  }
  .nav-links {
    display: flex;
    gap: 1.3rem;
  }
  .nav-links a {
    opacity: 0.7;
    transition: opacity 140ms ease;
  }
  .nav-section {
    flex: 0 1 auto;
    color: var(--muted);
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: pre;
    min-width: 0;
  }
  .nav-progress {
    position: absolute;
    left: 0;
    right: 0;
    bottom: -1px;
    height: 2px;
    background: var(--accent);
    transform-origin: 0 50%;
    opacity: 0;
    transition: opacity 240ms ease;
  }
  .nav-progress.show {
    opacity: 1;
  }
  @media (max-width: 640px) {
    .crumb,
    .crumb-title {
      display: none;
    }
  }
  @media print {
    .nav {
      display: none;
    }
  }
</style>
