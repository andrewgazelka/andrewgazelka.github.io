<script lang="ts">
  /**
   * A dark, non-accreting black hole drifting in front of a procedural Milky Way.
   * Each pixel is ray-traced back through the point-mass lens equation,
   *   β = θ − θ_E² θ / |θ|²,
   * so background stars passing behind the hole stretch into arcs and Einstein rings.
   * The lens follows the pointer (see ShaderCanvas).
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
vec2 hash22(vec2 p) {
  vec3 p3 = fract(vec3(p.xyx) * vec3(.1031, .1030, .0973));
  p3 += dot(p3, p3.yzx + 33.33);
  return fract((p3.xx + p3.yz) * p3.zy);
}
float noise(vec2 p) {
  vec2 i = floor(p), f = fract(p);
  vec2 u = f * f * (3. - 2. * f);
  return mix(mix(hash12(i), hash12(i + vec2(1, 0)), u.x),
             mix(hash12(i + vec2(0, 1)), hash12(i + vec2(1, 1)), u.x), u.y);
}
float fbm(vec2 p) {
  float a = .5, s = 0.;
  for (int i = 0; i < 6; i++) { s += a * noise(p); p = p * 2.03 + 17.1; a *= .5; }
  return s;
}

vec3 stars(vec2 p, float cell, float density, float size, float seed) {
  vec2 g = p / cell;
  vec2 id = floor(g), f = fract(g);
  vec3 col = vec3(0);
  for (int y = -1; y <= 1; y++)
  for (int x = -1; x <= 1; x++) {
    vec2 o = vec2(x, y);
    vec2 cid = id + o + seed * 101.;
    if (hash12(cid) > density) continue;
    vec2 d = (f - o - hash22(cid)) * cell;
    float b = pow(hash12(cid + 7.1), 7.);
    float r = size * (.55 + 1.7 * b);
    float t = hash12(cid + 3.3);
    vec3 tint = t < .25 ? vec3(1., .74, .52) : t < .7 ? vec3(1., .95, .88) : vec3(.72, .83, 1.);
    float twinkle = .85 + .15 * sin(uTime * (1. + 3. * hash12(cid + 9.)) + 6.28 * t);
    col += tint * (.45 + 7. * b) * twinkle * exp(-dot(d, d) / (r * r));
  }
  return col;
}

vec3 sky(vec2 s, vec2 view) {
  vec2 dir = normalize(vec2(1., -.38));
  float across = dot(s - view * vec2(.42, .55), vec2(-dir.y, dir.x));
  float bw = view.y * .34;
  float band = exp(-across * across / (2. * bw * bw));
  float n1 = fbm(s / 320.);
  float n2 = fbm(s / 110. + 4.);
  float dust = smoothstep(.48, .78, fbm(s / 150. + 9.));
  vec3 col = band * (vec3(.12, .14, .24) * n1 * 3. + vec3(.36, .22, .12) * pow(n2, 3.) * 3.2);
  col *= 1. - .75 * dust * band;
  col += stars(s, 7., .16 + .34 * band, .5, 1.) * (1. - .5 * dust * band);
  col += stars(s, 23., .30, .75, 2.);
  col += stars(s, 80., .45, 1.15, 3.);
  return col;
}

void main() {
  float uRE = clamp(uScale * .22, 64., 170.);
  vec2 view = uRes / uDpr;
  vec2 frag = vec2(gl_FragCoord.x, uRes.y - gl_FragCoord.y) / uDpr;
  vec2 th = frag - uPointer;
  float r2 = max(dot(th, th), 1e-3);
  float r = sqrt(r2);
  vec2 s = frag - uRE * uRE * th / r2 + vec2(uTime * 4.5, uTime * 1.1);
  vec3 col = sky(s, view);

  float rs = uRE * .4;
  col *= smoothstep(rs * .97, rs * 1.08, r);
  col += vec3(1., .7, .42) * exp(-pow((r - rs * 1.1) / 1.6, 2.)) * .16;

  col += vec3(.010, .012, .018);
  col = 1. - exp(-col * 1.3);
  vec2 uv = frag / view;
  col *= mix(.7, 1., smoothstep(.95, .25, length((uv - .5) * vec2(1., 1.3))));

  // Scrim behind the title: left side on wide screens, bottom on narrow ones.
  float wide = (1. - smoothstep(0., .62, uv.x)) * .82 + smoothstep(.55, 1., uv.y) * .7;
  float narrow = smoothstep(.3, .62, uv.y) * .9;
  col *= 1. - clamp(mix(wide, narrow, uNarrow), 0., .94);

  // Dither to hide 8-bit banding in the dark gradients.
  col += (hash12(gl_FragCoord.xy + fract(uTime) * 61.) - .5) / 255.;
  outColor = vec4(col, 1.);
}`;

  const home = (w: number, h: number) => (w >= 860 ? { x: w * 0.73, y: h * 0.44 } : { x: w * 0.64, y: h * 0.28 });
</script>

<ShaderCanvas frag={FRAG} {home} />
