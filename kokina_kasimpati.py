"""Kokina ve kasımpatıdan oluşan ASCII animasyonunu üretir.

Kullanım
    python bir_buket_ascii.py
    python bir_buket_ascii.py --output buket.html
"""

import argparse
import json
import math
from pathlib import Path
from random import Random


def bouquet():
    rng = Random(18)
    flowers = []
    specifications = [
        (454, 206, 93, "lemon", 0.4, 369),
        (289, 355, 80, "ivory", 0.9, 354),
        (500, 413, 85, "lemon", 1.0, 379),
        (374, 300, 119, "ivory", 0.2, 363),
    ]
    for x, y, radius, palette, delay, stem_base in specifications:
        rings = []
        for index, (count, length, width) in enumerate(
            [(25, 1, .094), (22, .82, .090), (19, .64, .088),
             (16, .49, .078), (14, .35, .069), (11, .24, .051), (9, .14, .040)]
        ):
            petals = []
            for n in range(count):
                angle = (n + .37 * index) * math.tau / count + rng.uniform(-.07, .07)
                petals.append([
                    round(angle, 4), round(radius * length * rng.uniform(.88, 1.1), 2),
                    round(radius * width * rng.uniform(.8, 1.27), 2),
                    round(rng.uniform(-.43, .43), 3), rng.randrange(3),
                ])
            rings.append(petals)
        flowers.append(dict(x=x, y=y, radius=radius, palette=palette, delay=delay,
                            base=stem_base, rings=rings))

    clusters = []
    for x, y, size, base in [
        (203, 209, 42, 359), (549, 257, 37, 380), (162, 351, 47, 355),
        (586, 393, 40, 385), (243, 467, 35, 357), (488, 510, 31, 373),
    ]:
        berries = []
        for n in range(15):
            angle = n * 2.399963
            distance = size * math.sqrt(n / 15) * rng.uniform(.89, 1.13)
            berries.append([
                round(math.cos(angle) * distance, 2),
                round(math.sin(angle) * distance * .82, 2),
                round(rng.uniform(8, 13.2) * size / 42, 2), rng.randrange(3),
            ])
        clusters.append(dict(x=x, y=y, base=base, berries=sorted(berries, key=lambda b: b[1])))

    leaves = []
    for x, y, angle, length, width, broad in [
        (197, 230, -99, 98, 16, 0), (205, 213, 3, 97, 13, 0),
        (207, 220, 59, 79, 15, 0), (167, 352, -99, 86, 18, 0),
        (177, 353, -43, 101, 19, 0), (143, 371, -138, 74, 12, 0),
        (238, 433, -85, 106, 22, 0), (235, 461, -111, 82, 18, 0),
        (225, 477, -145, 88, 18, 0), (282, 546, -123, 96, 21, 0),
        (551, 265, 59, 91, 15, 0), (552, 250, 9, 99, 15, 0),
        (554, 274, 112, 94, 16, 0), (589, 402, 58, 89, 15, 0),
        (588, 411, 114, 88, 16, 0), (590, 413, 148, 86, 16, 0),
        (499, 501, 93, 102, 18, 0), (503, 516, 136, 92, 16, 0),
        (436, 562, 129, 94, 20, 0), (322, 448, -148, 95, 23, 1),
        (306, 478, -111, 106, 24, 1), (382, 500, 33, 91, 24, 1),
        (434, 458, 79, 115, 26, 1), (394, 550, 51, 94, 22, 1),
        (278, 267, -36, 80, 22, 1), (523, 349, 72, 77, 20, 1),
        (408, 226, -19, 81, 21, 1), (325, 381, 178, 69, 24, 1),
        (319, 569, -81, 87, 21, 0), (406, 588, 111, 103, 22, 0),
    ]:
        leaves.append([x, y, math.radians(angle), length, width, broad, rng.randrange(3)])
    return dict(flowers=flowers, clusters=clusters, leaves=leaves)


HTML = r"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#000000">
<title>♡</title>
<style>
  * { box-sizing: border-box; }
  html { color-scheme: dark; }
  body {
    margin: 0; min-height: 100svh; display: grid; place-items: center;
    background: #000; color: #e9dcd2; font: 13px Consolas, "Courier New", monospace;
  }
  main { width: min(100%, 940px); padding: 16px clamp(10px, 3.5vw, 32px); }
  header { display: flex; align-items: center; justify-content: flex-end; gap: 8px; margin-bottom: 8px; }
  .controls { display: flex; gap: 6px; }
  button {
    font: inherit; color: #d7c7be; background: #0d0809; padding: 6px 9px;
    border: 1px solid #4d3035; border-radius: 3px; cursor: pointer;
  }
  button:hover { color: #fff; border-color: #bd5e6a; }
  button:focus-visible { outline: 2px solid #ff7582; outline-offset: 2px; }
  canvas { display: block; width: 100%; aspect-ratio: 760 / 670; max-height: 84svh; }
</style>
</head>
<body>
<main>
  <header>
    <div class="controls">
      <button id="restart" type="button">Baştan</button>
      <button id="play" type="button">Duraklat</button>
    </div>
  </header>
  <canvas id="art" role="img" aria-label="Siyah zeminde renkli kod karakterlerinden oluşan kokina ve kasımpatı animasyonu."></canvas>
</main>
<script id="bouquet" type="application/json">__BOUQUET__</script>
<script>
"use strict";
const { flowers, clusters, leaves } = JSON.parse(document.getElementById("bouquet").textContent);
const art = document.getElementById("art");
const play = document.getElementById("play");
const restart = document.getElementById("restart");
const screen = art.getContext("2d", { alpha: false });
const stencil = document.createElement("canvas");
const paint = stencil.getContext("2d", { willReadFrequently: true });
const preference = matchMedia("(prefers-reduced-motion: reduce)");
const width = 760;
const height = 716;
const bottom = 682;
const tau = 2 * Math.PI;
const palettes = {
  ivory: [
    ["#8c581f", "#d5a65f", "#fff7da", "#d9b67a"],
    ["#9a6626", "#e9c78a", "#fffbe9", "#e2c899"],
    ["#91642b", "#e2be83", "#fff0bf", "#cda36b"],
  ],
  lemon: [
    ["#926320", "#d9aa4a", "#ffe7a3", "#d1a153"],
    ["#895716", "#dfad49", "#fff0ba", "#cea558"],
    ["#a06a26", "#e5b85d", "#ffedab", "#c7984f"],
  ],
};
const greens = [
  ["#172f26", "#47624a", "#73836a"],
  ["#1b3930", "#32604a", "#7b8b65"],
  ["#283d25", "#566b3d", "#8a9766"],
];
const reds = [
  ["#f39d83", "#c53e35", "#651b24"],
  ["#ffac87", "#af302b", "#581c24"],
  ["#ed826b", "#a72b31", "#591a29"],
];
function line(ink, thickness) {
  paint.strokeStyle = ink;
  paint.lineWidth = thickness;
  paint.lineCap = "round";
  paint.stroke();
}

function wind(y, phase) {
  const heightRatio = (bottom - y) / 560;
  return heightRatio * (35 * Math.sin(phase + y * .004) + 9 * Math.sin(phase * 2.2));
}

function stem(item, time) {
  const x = item.x + wind(item.y, time);
  const { y, base } = item;
  paint.beginPath();
  paint.moveTo(base, bottom);
  paint.bezierCurveTo(base - 7, 600, x + (base - x) * .28, y + 150, x, y + 1);
  line("#253c2e", 4.3);
  line("#768060", 1.35);
}

function foliage(data, phase, growth) {
  const [x, y, angle, length, width, broad, tint] = data;
  paint.save();
  paint.translate(x + wind(y, phase), y);
  paint.rotate(angle + (1 - growth) * .7 + .16 * Math.sin(phase + x * .02));
  paint.scale(growth, growth);
  const [dark, middle, highlight] = greens[tint];
  const fill = paint.createLinearGradient(-width, -length * .5, width, -length * .45);
  fill.addColorStop(0, dark);
  fill.addColorStop(.49, middle);
  fill.addColorStop(1, dark);
  paint.fillStyle = fill;
  paint.beginPath();
  paint.moveTo(0, 0);
  if (broad) {
    paint.bezierCurveTo(-width * .35, -length * .07, -width * 1.1, -length * .2, -width, -length * .34);
    paint.bezierCurveTo(-width * .7, -length * .29, -width * 1.12, -length * .47, -width * .77, -length * .62);
    paint.bezierCurveTo(-width * .48, -length * .56, -width * .8, -length * .79, 0, -length);
    paint.bezierCurveTo(width * .78, -length * .78, width * .45, -length * .63, width * .79, -length * .66);
    paint.bezierCurveTo(width * 1.15, -length * .48, width * .69, -length * .37, width, -length * .36);
    paint.bezierCurveTo(width * 1.1, -length * .2, width * .44, -length * .08, 0, 0);
  } else {
    paint.bezierCurveTo(-width * 1.28, -length * .24, -width * .9, -length * .69, 0, -length);
    paint.bezierCurveTo(width * .85, -length * .72, width * 1.32, -length * .21, 0, 0);
  }
  paint.fill();
  line("#25382e97", .9);
  paint.beginPath();
  paint.moveTo(0, -3);
  paint.quadraticCurveTo(width * .14, -length * .52, 0, -length * .95);
  line(highlight + "b8", 1.2);
  paint.beginPath();
  for (let n = 1; n <= 5; n++) {
    const p = n / 7;
    for (const side of [-1, 1]) {
      paint.moveTo(width * .065, -length * p);
      paint.quadraticCurveTo(side * width * .45, -length * (p + .07),
        side * width * Math.sin(p * Math.PI) * .67, -length * (p + .16));
    }
  }
  line(highlight + "66", .72);
  paint.restore();
}

function fruit(cluster, phase, growth) {
  const x = cluster.x + wind(cluster.y, phase);
  paint.save();
  paint.translate(x, cluster.y);
  paint.scale(growth, growth);
  paint.rotate(.12 * Math.sin(phase + cluster.x * .014));
  for (const [dx, dy] of cluster.berries) {
    paint.beginPath();
    paint.moveTo(4, 30);
    paint.quadraticCurveTo(dx * .56, (dy + 29) * .7, dx, dy);
    line("#536443", 1.6);
  }
  for (const [dx, dy, r, color] of cluster.berries) {
    const [glint, mid, shade] = reds[color];
    const skin = paint.createRadialGradient(dx - .35 * r, dy - .42 * r, .04 * r, dx, dy, r);
    skin.addColorStop(0, glint);
    skin.addColorStop(.34, mid);
    skin.addColorStop(.78, mid);
    skin.addColorStop(1, shade);
    paint.fillStyle = skin;
    paint.beginPath();
    paint.ellipse(dx, dy, r * 1.04, r, -.2, 0, tau);
    paint.fill();
    line("#742623a6", .8);
    paint.fillStyle = "#ffdbc29c";
    paint.beginPath();
    paint.ellipse(dx - r * .34, dy - r * .45, r * .17, r * .082, -.45, 0, tau);
    paint.fill();
    paint.fillStyle = "#632b2b";
    paint.beginPath();
    paint.ellipse(dx + r * .19, dy + r * .26, r * .10, r * .073, .6, 0, tau);
    paint.fill();
  }
  paint.restore();
}

function petal(data, outer, opening, palette, shift) {
  const [angle, length, width, curl, variant] = data;
  const reach = length * (.12 + .88 * opening);
  const span = width * (.30 + .70 * opening);
  const tip = curl * span + shift * reach;
  const [shade, middle, bright, edge] = palette[variant];
  paint.save();
  paint.rotate(angle);
  const fill = paint.createLinearGradient(0, 0, tip, -reach);
  fill.addColorStop(0, shade);
  fill.addColorStop(.46, middle);
  fill.addColorStop(.91, bright);
  fill.addColorStop(1, middle);
  paint.fillStyle = fill;
  paint.beginPath();
  paint.moveTo(0, 1);
  paint.bezierCurveTo(-span * .67, -reach * .26, tip - span * 1.14, -reach * .73, tip - span * .65, -reach * .92);
  paint.bezierCurveTo(tip - span * .35, -reach * 1.04, tip + span * .57, -reach * 1.01, tip + span * .76, -reach * .90);
  paint.bezierCurveTo(tip + span * 1.03, -reach * .72, span * .49, -reach * .27, 0, 1);
  paint.fill();
  line(edge + "c5", outer ? .82 : .58);
  paint.beginPath();
  paint.moveTo(0, -reach * .19);
  paint.quadraticCurveTo(tip * .64, -reach * .57, tip - span * .12, -reach * .89);
  line("#fff7db6f", .68);
  paint.restore();
}

function blossom(flower, phase, seconds) {
  const time = seconds - 2.0 - flower.delay;
  if (time < 0) return;
  const open = ease(0, 3.7, time);
  const breath = Math.sin(phase * 1.16 + flower.x * .015);
  const { x, y, radius, palette, rings } = flower;
  paint.save();
  paint.translate(x + wind(y, phase), y);
  paint.rotate(.17 * breath + (x - 380) / 870);
  paint.scale(1, .85 + .11 * breath);
  const core = paint.createRadialGradient(-radius * .023, -radius * .025, 0, 0, 0, radius * .25);
  core.addColorStop(0, "#ecc17a");
  core.addColorStop(.63, "#a66d2e");
  core.addColorStop(1, "#886334");
  paint.fillStyle = core;
  paint.beginPath();
  paint.arc(0, 0, radius * (.045 + .12 * open), 0, tau);
  paint.fill();
  for (let layer = 0; layer < rings.length; layer++) {
    const ringDelay = .24 * (rings.length - 1 - layer);
    const unfolding = ease(ringDelay, ringDelay + 2.22, time);
    if (time < ringDelay) continue;
    for (const data of rings[layer]) {
      const ripple = Math.sin(data[0] * 3 + phase + layer * .48);
      const opening = unfolding * (1 + .045 * ripple);
      petal(data, layer < 3, opening, palettes[palette], breath * .067 * (1 - layer / 8));
    }
  }
  paint.fillStyle = "#e1ae61";
  for (let n = 0; n < 23; n++) {
    const angle = n * 2.399963;
    const rr = (radius / 11) * (.22 + .78 * open) * Math.sqrt(n / 23);
    paint.beginPath();
    paint.ellipse(Math.sin(angle) * rr, Math.cos(angle) * rr, 1.18, .85, angle, 0, tau);
    paint.fill();
  }
  paint.restore();
}

function ribbon() {
  for (const sign of [-1, 1]) {
    paint.beginPath();
    paint.moveTo(372, 617);
    paint.bezierCurveTo(372 + sign * 43, 582, 372 + sign * 69, 616, 372 + sign * 14, 624);
    paint.quadraticCurveTo(372 + sign * 47, 645, 372 + sign * 39, 673);
    line("#5f241a48", 5);
    line("#a34837", 3.2);
    line("#d18b61", .85);
  }
  const knot = paint.createLinearGradient(361, 607, 381, 631);
  knot.addColorStop(0, "#c87853");
  knot.addColorStop(1, "#883d2f");
  paint.fillStyle = knot;
  paint.beginPath();
  paint.ellipse(372, 618, 13, 7, -.18, 0, tau);
  paint.fill();
}



const code = [
  "from math import cos, sin, tau",
  "from dataclasses import dataclass",
  "KOKINA = (255, 48, 74)",
  "KASIMPATI = (255, 224, 161)",
  "class Buket:",
  "    def __init__(self, flowers, branches):",
  "        self.flowers = flowers",
  "        self.branches = branches",
  "def sway(y, phase):",
  "    return sin(phase + y * 0.008)",
  "def petal(angle, radius, time):",
  "    bloom = min(1.0, time / 4.1)",
  "    return cos(angle) * radius * bloom",
  "def draw_bouquet(stems, petals, berries):",
  "    for stem in stems:",
  "        draw(stem, color='green')",
  "    for blossom in petals:",
  "        blossom.open()",
  "    for berry in berries:",
  "        berry.glow = 0.8",
  "    return stems + petals + berries",
  "while time < duration:",
  "    phase = time * tau / period",
  "    frame = draw_bouquet(stems, petals, berries)",
  "    canvas.render(frame)",
  "    time += dt",
];
const dust = ".:+*";
const lines = code.map((line, i) => {
  const next = code[(i + 7) % code.length].trimStart();
  return (line + "  " + next + "  ").repeat(4);
});
let cols, rows, pixelWidth, pixelHeight, cellWidth, cellHeight;
let playing = true;
let elapsed = 0;
const duration = 14;
let previous = 0;
let clockStart = null;
let job = 0;

function hash(x, y) {
  let z = Math.imul(x + 13, 1597334677) ^ Math.imul(y + 19, 3812015801);
  z ^= z >>> 15;
  return (z >>> 0) / 4294967296;
}

function setup() {
  const bounds = art.getBoundingClientRect();
  const dpr = Math.min(2, devicePixelRatio || 1);
  pixelWidth = Math.round(bounds.width * dpr);
  pixelHeight = Math.round(bounds.height * dpr);
  if (!pixelWidth || !pixelHeight) return;
  cols = Math.min(150, Math.max(76, Math.round(bounds.width / 6)));
  rows = Math.min(86, Math.max(58, Math.round(cols * bounds.height / bounds.width * .64)));
  cellWidth = pixelWidth / cols;
  cellHeight = pixelHeight / rows;
  art.width = pixelWidth;
  art.height = pixelHeight;
  stencil.width = cols;
  stencil.height = rows;
  screen.font = "600 " + Math.floor(Math.min(cellWidth * 1.73, cellHeight * 1.15)) + "px Consolas, monospace";
  screen.textAlign = "center";
  screen.textBaseline = "middle";
  frame(elapsed);
}

function ease(start, end, time) {
  const t = Math.max(0, Math.min(1, (time - start) / (end - start)));
  return t * t * (3 - 2 * t);
}

function makeStencil(seconds, time) {
  paint.setTransform(1, 0, 0, 1, 0, 0);
  paint.clearRect(0, 0, cols, rows);
  paint.setTransform(cols / 760, 0, 0, rows / 670, 0, -rows * .036);
  const phase = seconds * (preference.matches ? .81 : 1.52);
  const stemTip = 689 - 580 * ease(0, 2.6, time);
  paint.save();
  paint.beginPath();
  paint.rect(0, stemTip, width, 700 - stemTip);
  paint.clip();
  for (const item of [...clusters, ...flowers]) stem(item, phase);
  paint.restore();
  for (const leaf of leaves) {
    const delay = .75 + (bottom - leaf[1]) / 275;
    if (time > delay) foliage(leaf, phase, ease(delay, delay + .95, time));
  }
  for (const cluster of clusters) {
    const delay = 1.3 + (bottom - cluster.y) / 320;
    if (time > delay) fruit(cluster, phase, ease(delay, delay + 1.26, time));
  }
  for (const flower of flowers) blossom(flower, phase, time);
  if (time > 1.15) ribbon();
  return paint.getImageData(0, 0, cols, rows).data;
}

function frame(seconds) {
  if (!cols || !rows) return;
  const time = seconds % duration;
  const ink = makeStencil(seconds, time);
  const dissolve = ease(11.1, 13.92, time);
  const growY = (689 - 580 * ease(0, 2.6, time) - 670 * .036) * pixelHeight / 670;
  screen.fillStyle = "#000";
  screen.fillRect(0, 0, pixelWidth, pixelHeight);
  const advance = Math.floor(seconds * 13);
  for (let row = 0; row < rows; row++) {
    const line = lines[row % lines.length];
    const offset = (Math.floor(seconds * (row % 3 + 2)) + 11 * row) % line.length;
    const y = (row + .54) * cellHeight;
    for (let col = 0; col < cols; col++) {
      const i = (row * cols + col) * 4;
      const opacity = ink[i + 3] / 255;
      const t = hash(col, row);
      const x = (col + .5) * cellWidth;
      const letter = line[(col + offset) % line.length];
      const scan = ((col * .47 + row + advance * .67) % 71) / 71;

      if (opacity < .09) {
        // İnce arka plan satırları, buket dışında kalan alanı siyah bırakır.
        const lineStart = Math.floor(hash(4, row) * (cols - 24));
        if (row % 6 === 2 && col >= lineStart && col < lineStart + 27 && letter !== " ") {
          screen.fillStyle = scan < .12 ? "#3b2329" : "#23151a";
          screen.fillText(letter, x, y);
        }
        continue;
      }

      const threshold = t * .74 + (1 - row / rows) * .26;
      if (dissolve > threshold) continue;
      const r = ink[i], g = ink[i + 1], b = ink[i + 2];
      const flare = .83 + .22 * t + (scan < .10 ? .32 : 0);
      const edgeGlow = time < 2.65 && Math.abs(y - growY) < cellHeight * 2 ? 1.45 : 1;
      const fade = 1 - ease(threshold - .20, threshold + .02, dissolve);
      const alpha = Math.min(1, (.44 + Math.sqrt(opacity) * .56) * flare * edgeGlow) * fade;
      const isBerry = r > g * 1.48 && r > b * 1.26 && r > 72;
      const isGreen = g > r * 1.04 && g > b;
      let rgb;
      if (isBerry) {
        rgb = [Math.min(255, r * 1.20 + 65), g * .90 + 24, b * 1.15 + 32];
      } else if (isGreen) {
        rgb = [r * .84 + 38, Math.min(226, g * 1.55 + 61), b * 1.09 + 44];
      } else {
        rgb = [Math.min(255, r * 1.10 + 27), Math.min(248, g + 30), Math.min(226, b + 24)];
      }
      screen.fillStyle = "rgba(" + rgb.map(Math.round).join(",") + "," + alpha.toFixed(2) + ")";
      const fallback = dust[Math.min(3, Math.floor(t * 4))];
      const char = (letter === " " || opacity < .28) ? fallback : letter;
      const drift = Math.sin(t * tau + time * 1.2) * dissolve * cellWidth * 3.5;
      screen.fillText(char, x + drift, y + dissolve * (1 + 8 * t) * cellHeight);
    }
  }
}

function tick(now) {
  if (clockStart === null) clockStart = now;
  if (!previous || now - previous >= 32) {
    frame(elapsed + Math.min((now - clockStart) / 1000, 3600));
    previous = now;
  }
  job = requestAnimationFrame(tick);
}

function setPlaying(active) {
  if (clockStart !== null) elapsed += Math.min((performance.now() - clockStart) / 1000, 3600);
  clockStart = null;
  previous = 0;
  playing = active;
  cancelAnimationFrame(job);
  play.textContent = active ? "Duraklat" : "Oynat";
  if (active) job = requestAnimationFrame(tick);
  else frame(elapsed);
}
play.addEventListener("click", () => setPlaying(!playing));
restart.addEventListener("click", () => {
  clockStart = null;
  elapsed = 0;
  setPlaying(true);
  frame(elapsed);
});
document.addEventListener("visibilitychange", () => {
  if (!document.hidden && playing) setPlaying(true);
});
new ResizeObserver(setup).observe(art);
setup();
setPlaying(playing);
</script>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description="Kokina ve kasımpatı animasyonu üretir.")
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".html"))
    args = parser.parse_args()
    output = HTML.replace("__BOUQUET__", json.dumps(bouquet(), separators=(",", ":")))
    args.output.write_text(output, encoding="utf-8")
    print(args.output.resolve())


if __name__ == "__main__":
    main()
