import katex from 'katex';
import type { PreprocessorGroup } from 'svelte/compiler';

/**
 * Build-time typesetting for paper pages (files under src/routes/papers/):
 *  - `$$tex$$` (display) and `$tex$` (inline) become KaTeX HTML, so no math JS ships to the browser.
 *  - Runs of capitals in prose (ASI, METI, G-HAT) are wrapped in <abbr> and set in small caps.
 * <script> and <style> blocks are left alone. Braces in KaTeX output are entity-escaped so Svelte
 * does not read them as expressions.
 */
export function paperPreprocess(): PreprocessorGroup {
  return {
    name: 'paper-typeset',
    markup({ content, filename }) {
      if (!filename || !/[\\/]routes[\\/]papers[\\/]/.test(filename)) return;

      const held: string[] = [];
      const hold = (s: string) => `\u0000${held.push(s) - 1}\u0000`;

      let out = content
        .replace(/<(script|style)[\s\S]*?<\/\1>/g, hold)
        .replace(/<svelte:head>[\s\S]*?<\/svelte:head>/g, hold)
        .replace(/\$\$([\s\S]+?)\$\$/g, (_, tex: string) => hold(render(tex, true)))
        .replace(/\$([^$\n]+?)\$/g, (_, tex: string) => hold(render(tex, false)));

      // Small caps for acronyms, only in text between tags and outside {expressions}.
      out = out
        .split(/(<[^>]*>|\{[^}]*\})/)
        .map((part, i) =>
          i % 2 === 1 ? part : part.replace(/\b([A-Z][A-Z-]*[A-Z])(?=s?\b)/g, '<abbr>$1</abbr>')
        )
        .join('');

      out = out.replace(/\u0000(\d+)\u0000/g, (_, i: string) => held[Number(i)]);
      return { code: out };
    }
  };
}

function render(tex: string, display: boolean): string {
  const html = katex.renderToString(tex.trim(), {
    displayMode: display,
    throwOnError: true,
    output: 'htmlAndMathml'
  });
  return html.replace(/\{/g, '&#123;').replace(/\}/g, '&#125;');
}
