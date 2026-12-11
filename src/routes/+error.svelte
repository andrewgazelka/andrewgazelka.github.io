<script lang="ts">
  import { page } from '$app/state';
</script>

<svelte:head><title>{page.status} · Andrew Gazelka</title></svelte:head>

<main class="home">
  <h1>{page.status === 404 ? 'Not found' : 'Error'}</h1>
  <p class="muted">Nothing lives here.</p>
  <nav><a href="/">Andrew Gazelka</a></nav>
</main>
