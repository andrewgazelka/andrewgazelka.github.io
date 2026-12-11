<script lang="ts">
  import '@fontsource-variable/source-serif-4/opsz.css';
  import '@fontsource-variable/source-serif-4/opsz-italic.css';
  import serif from '@fontsource-variable/source-serif-4/files/source-serif-4-latin-opsz-normal.woff2?url';
  import '../app.css';
  let { children } = $props();
</script>

<svelte:head>
  <link rel="preload" as="font" type="font/woff2" href={serif} crossorigin="anonymous" />
</svelte:head>

{@render children()}
