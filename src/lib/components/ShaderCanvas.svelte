<script lang="ts">
  /**
   * Full-bleed WebGL2 fragment shader for a paper cover. Supplies
   *   uRes (device px), uDpr, uTime (s), uScale (min CSS-px side), uNarrow (1 below 860px),
   *   uPointer (CSS px, top-left origin): eases toward the mouse, else drifts around `home`.
   * Pauses offscreen and in hidden tabs; one still frame under prefers-reduced-motion.
   * Adds class `live` once running, so a CSS fallback beside it can hide.
   */
  let {
    frag,
    home
  }: { frag: string; home: (w: number, h: number) => { x: number; y: number } } = $props();
  let canvas: HTMLCanvasElement;

  const VERT = `#version 300 es
in vec2 p;
void main() { gl_Position = vec4(p, 0.0, 1.0); }`;

  $effect(() => {
    const gl = canvas.getContext('webgl2', { antialias: false, premultipliedAlpha: false });
    if (!gl) return;

    const compile = (type: number, src: string) => {
      const sh = gl.createShader(type)!;
      gl.shaderSource(sh, src);
      gl.compileShader(sh);
      if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(sh) ?? 'shader');
      return sh;
    };
    const prog = gl.createProgram()!;
    gl.attachShader(prog, compile(gl.VERTEX_SHADER, VERT));
    gl.attachShader(prog, compile(gl.FRAGMENT_SHADER, frag));
    gl.linkProgram(prog);
    gl.useProgram(prog);

    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    const loc = gl.getAttribLocation(prog, 'p');
    gl.enableVertexAttribArray(loc);
    gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);

    const u = (n: string) => gl.getUniformLocation(prog, n);
    const uRes = u('uRes'), uDpr = u('uDpr'), uPointer = u('uPointer'), uScale = u('uScale'), uTime = u('uTime'), uNarrow = u('uNarrow');

    const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    let w = 0, h = 0, dpr = 1;
    let lens = { x: 0, y: 0 };
    let target: { x: number; y: number } | null = null;

    const resize = () => {
      const r = canvas.getBoundingClientRect();
      w = r.width;
      h = r.height;
      // Cap the pixel count so large screens stay smooth.
      dpr = Math.min(devicePixelRatio || 1, 2, Math.sqrt(3_200_000 / Math.max(1, w * h)));
      canvas.width = Math.round(w * dpr);
      canvas.height = Math.round(h * dpr);
      gl.viewport(0, 0, canvas.width, canvas.height);
      if (!target) lens = home(w, h);
      if (still) frame(0);
    };

    const t0 = performance.now();
    let raf = 0;
    let onscreen = true;

    function frame(now: number) {
      const t = still ? 12 : (now - t0) / 1000;
      const base = home(w, h);
      const goal = target ?? { x: base.x + Math.sin(t * 0.13) * 14, y: base.y + Math.cos(t * 0.17) * 9 };
      lens.x += (goal.x - lens.x) * 0.045;
      lens.y += (goal.y - lens.y) * 0.045;
      if (still) lens = base;
      gl!.uniform2f(uRes, canvas.width, canvas.height);
      gl!.uniform1f(uDpr, dpr);
      gl!.uniform2f(uPointer, lens.x, lens.y);
      gl!.uniform1f(uScale, Math.min(w, h));
      gl!.uniform1f(uTime, t);
      gl!.uniform1f(uNarrow, w >= 860 ? 0 : 1);
      gl!.drawArrays(gl!.TRIANGLES, 0, 3);
    }

    const loop = (now: number) => {
      frame(now);
      if (onscreen && !document.hidden) raf = requestAnimationFrame(loop);
    };
    const start = () => {
      cancelAnimationFrame(raf);
      if (!still && onscreen && !document.hidden) raf = requestAnimationFrame(loop);
    };

    const ro = new ResizeObserver(resize);
    ro.observe(canvas);
    resize();

    const io = new IntersectionObserver(([e]) => {
      onscreen = e.isIntersecting;
      start();
    });
    io.observe(canvas);
    document.addEventListener('visibilitychange', start);

    const host = canvas.parentElement!;
    const move = (e: PointerEvent) => {
      if (e.pointerType !== 'mouse' || still) return;
      const r = canvas.getBoundingClientRect();
      target = { x: e.clientX - r.left, y: e.clientY - r.top };
    };
    const leave = () => (target = null);
    host.addEventListener('pointermove', move);
    host.addEventListener('pointerleave', leave);

    canvas.classList.add('live');
    start();

    return () => {
      cancelAnimationFrame(raf);
      ro.disconnect();
      io.disconnect();
      document.removeEventListener('visibilitychange', start);
      host.removeEventListener('pointermove', move);
      host.removeEventListener('pointerleave', leave);
    };
  });
</script>

<canvas bind:this={canvas} aria-hidden="true"></canvas>

<style>
  canvas {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    display: block;
    opacity: 0;
    transition: opacity 1.2s ease;
  }
  canvas:global(.live) {
    opacity: 1;
  }
</style>
