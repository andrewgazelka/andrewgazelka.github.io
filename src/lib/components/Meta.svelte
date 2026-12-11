<script lang="ts">
  /**
   * <head> tags for link previews (Open Graph, Twitter/X large card) and search.
   * `image` is a path under static/, rendered by `bun run og` at 1200×630.
   */
  import { SITE, SITE_NAME } from '#lib/site.ts';

  let {
    title,
    shareTitle = title,
    description,
    path,
    image,
    imageAlt,
    type = 'website',
    published
  }: {
    title: string;
    /** Title in link previews, which already show the site name. */
    shareTitle?: string;
    description: string;
    path: string;
    image: string;
    imageAlt: string;
    type?: 'website' | 'article';
    published?: string;
  } = $props();

  const url = $derived(SITE + path);
  const img = $derived(SITE + image);
</script>

<svelte:head>
  <title>{title}</title>
  <meta name="description" content={description} />
  <link rel="canonical" href={url} />
  <meta property="og:site_name" content={SITE_NAME} />
  <meta property="og:type" content={type} />
  <meta property="og:title" content={shareTitle} />
  <meta property="og:description" content={description} />
  <meta property="og:url" content={url} />
  <meta property="og:locale" content="en_US" />
  <meta property="og:image" content={img} />
  <meta property="og:image:type" content="image/jpeg" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content={imageAlt} />
  {#if type === 'article'}
    <meta property="article:author" content={SITE_NAME} />
    {#if published}<meta property="article:published_time" content={published} />{/if}
  {/if}
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:creator" content="@andrewgazelka" />
  <meta name="twitter:title" content={shareTitle} />
  <meta name="twitter:description" content={description} />
  <meta name="twitter:image" content={img} />
  <meta name="twitter:image:alt" content={imageAlt} />
</svelte:head>
