<script lang="ts">
  /**
   * Cover for "Experience as Ground": a slowly flowing, domain-warped landscape in blood red and
   * ember, drawn with faint contour lines. Where the pointer rests (attention), the field turns
   * vivid and its contours sharpen; elsewhere it stays dim.
   */
  import ShaderCanvas from './ShaderCanvas.svelte';

  const FRAG = `#version 300 es
precision highp float;
uniform vec2 uRes;
uniform float uDpr;
uniform vec2 uPointer;
uniform float uScale;
uniform float uTime;
uniform float uNarrow;
out vec4 outColor;

float hash12(vec2 p) {
  vec3 p3 = fract(vec3(p.xyx) * .1031);
  p3 += dot(p3, p3.yzx + 33.33);
  return fract((p3.x + p3.y) * p3.z);
}
float noise(vec2 p) {
  vec2 i = floor(p), f = fract(p);
  vec2 u = f * f * (3. - 2. * f);
  return mix(mix(hash12(i), hash12(i + vec2(1, 0)), u.x),
             mix(hash12(i + vec2(0, 1)), hash12(i + vec2(1, 1)), u.x), u.y);
}
const mat2 R = mat2(.8, .6, -.6, .8);
float fbm(vec2 p) {
  float a = .5, s = 0.;
  for (int i = 0; i < 5; i++) { s += a * noise(p); p = R * p * 2.02 + 11.7; a *= .5; }
  return s;
}

void main() {
  vec2 view = uRes / uDpr;
  vec2 frag = vec2(gl_FragCoord.x, uRes.y - gl_FragCoord.y) / uDpr;
  vec2 uv = frag / view;
  vec2 p = frag / uScale * 1.35;
  float t = uTime * .03;

  // Two levels of domain warping give the slow, folded, ink-in-water flow.
  vec2 q = vec2(fbm(p + vec2(0., t)), fbm(p + vec2(5.2, 1.3) - t * .8));
  vec2 r = vec2(fbm(p + 3.4 * q + vec2(1.7, 9.2) + t * 1.4), fbm(p + 3.4 * q + vec2(8.3, 2.8) - t));
  float f = fbm(p + 3. * r);

  // Attention: a soft pool of vividness around the pointer.
  vec2 d = (frag - uPointer) / uScale;
  float att = exp(-dot(d, d) * 4.);

  vec3 ink = vec3(.010, .007, .009);
  vec3 blood = vec3(.36, .025, .04);
  vec3 ember = vec3(.95, .38, .16);
  vec3 col = mix(ink, blood, smoothstep(.28, .86, f));
  col = mix(col, ember, smoothstep(.7, 1.1, f * (.5 + length(r))) * (.25 + .75 * att));
  col *= .2 + .8 * f * f;

  // Contour lines: the landscape of experience.
  float lv = f * 10.;
  float g = abs(fract(lv) - .5);
  float line = 1. - smoothstep(0., 1.3 * fwidth(lv), g);
  col += line * (.018 + .16 * att) * vec3(1., .74, .6);

  col *= mix(.55, 1.9, att);
  col = 1. - exp(-col * 1.4);
  col *= mix(.72, 1., smoothstep(1., .3, length((uv - .5) * vec2(1., 1.25))));

  // Scrim behind the title: left side on wide screens, bottom on narrow ones.
  float wide = (1. - smoothstep(0., .62, uv.x)) * .8 + smoothstep(.55, 1., uv.y) * .7;
  float narrow = smoothstep(.3, .62, uv.y) * .9;
  col *= 1. - clamp(mix(wide, narrow, uNarrow), 0., .94);

  col += (hash12(gl_FragCoord.xy + fract(uTime) * 61.) - .5) / 255.;
  outColor = vec4(col, 1.);
}`;

  const home = (w: number, h: number) => (w >= 860 ? { x: w * 0.72, y: h * 0.42 } : { x: w * 0.62, y: h * 0.26 });
</script>

<ShaderCanvas frag={FRAG} {home} />
