<script lang="ts">
  import LensSky from '#lib/components/LensSky.svelte';
  import ExperienceField from '#lib/components/ExperienceField.svelte';
  let { data } = $props();
  // Each paper's share image uses that paper's cover.
  const Cover = $derived(data.slug === 'experience-as-ground' ? ExperienceField : LensSky);
</script>

<div class="og">
  <Cover />
  <div class="text">
    <div class="kicker">{data.kicker}</div>
    <h1>{data.title}</h1>
    <p class="sub">{data.subtitle}</p>
    {#if data.byline}<div class="by">{data.byline}<span>andrewgazelka.github.io</span></div>{/if}
  </div>
</div>

<style>
  :global(html, body) { margin: 0; background: #06070a; }
  .og {
    position: relative;
    width: 1200px;
    height: 630px;
    overflow: hidden;
    color: #f3efe6;
    font-family: var(--font);
  }
  .text {
    position: absolute;
    left: 72px;
    bottom: 64px;
    width: 600px;
  }
  .kicker {
    font-size: 17px;
    font-weight: 650;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: rgba(243, 239, 230, 0.6);
    margin-bottom: 26px;
  }
  h1 {
    font-size: 92px;
    line-height: 0.98;
    letter-spacing: -0.03em;
    font-weight: 600;
    margin: 0 0 24px;
    text-wrap: balance;
    text-shadow: 0 2px 30px rgba(0, 0, 0, 0.5);
  }
  .sub {
    font-size: 28px;
    line-height: 1.32;
    font-style: italic;
    color: rgba(243, 239, 230, 0.78);
    margin: 0;
    text-wrap: balance;
  }
  .by {
    display: flex;
    gap: 28px;
    margin-top: 34px;
    font-size: 21px;
    color: rgba(243, 239, 230, 0.92);
  }
  .by span { color: rgba(243, 239, 230, 0.5); }
</style>
