"""Kokina ve kasımpatı buketini tek dosyalık bir web animasyonuna dönüştürür.

Kullanım
    python kokina_kasimpati.py
    python kokina_kasimpati.py --output buket.html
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


HTML = """<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#f2ead8">
<title>Bir Buket ♡</title>
<style>
  * { box-sizing: border-box; }
  body {
    margin: 0; min-height: 100svh; display: grid; place-items: center;
    color: #302c22; background: #e8ddc9;
    font-family: Georgia, "Times New Roman", serif;
  }
  main { width: min(100%, 900px); padding: clamp(12px, 3vw, 28px); }
  article {
    overflow: hidden; border: 1px solid #79674850;
    background: #f3ebd9; box-shadow: 0 16px 72px #563e251f;
  }
  header {
    position: relative; z-index: 1; display: flex; align-items: baseline;
    justify-content: space-between; flex-wrap: wrap; gap: 10px 24px;
    padding: clamp(17px, 4vw, 32px) clamp(20px, 5vw, 44px) 5px;
  }
  h1 { font-size: clamp(25px, 5vw, 47px); font-weight: normal; margin: 0; }
  button {
    border: 1px solid #76694d86; border-radius: 3px; background: #f8f1e2;
    padding: 8px 12px; font: 13px system-ui, sans-serif; color: #302c22; cursor: pointer;
  }
  button:focus-visible { outline: 2px solid #9d342c; outline-offset: 3px; }
  canvas {
    display: block; width: 100%; height: auto;
    max-height: min(75svh, 760px); object-fit: contain;
  }
</style>
</head>
<body>
<main>
  <article>
    <header>
      <h1>Bir Buket ♡</h1>
      <button id="play" type="button">Duraklat</button>
    </header>
    <canvas id="art" width="760" height="716" role="img"
      aria-label="Kırmızı kokina meyveleri, koyu yeşil yapraklar ve yavaşça açılan krem rengi kasımpatılardan bir buket."></canvas>
  </article>
</main>
<script id="bouquet" type="application/json">__BOUQUET__</script>
<script>
"use strict";
const { flowers, clusters, leaves } = JSON.parse(document.getElementById("bouquet").textContent);
const canvas = document.getElementById("art");
const paint = canvas.getContext("2d");
const button = document.getElementById("play");
const reducedMotion = matchMedia("(prefers-reduced-motion: reduce)");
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
const scale = Math.min(2, window.devicePixelRatio || 1);
canvas.width = Math.round(width * scale);
canvas.height = Math.round(height * scale);
paint.setTransform(scale, 0, 0, scale, 0, 0);

const paper = document.createElement("canvas");
paper.width = width;
paper.height = height;
const paperInk = paper.getContext("2d");
const light = paperInk.createRadialGradient(352, 288, 60, 375, 340, 510);
light.addColorStop(0, "#fff9eb");
light.addColorStop(.66, "#f3ebd9");
light.addColorStop(1, "#e5d6be");
paperInk.fillStyle = light;
paperInk.fillRect(0, 0, width, height);
let seed = 1849;
function random() {
  seed = (Math.imul(1664525, seed) + 1013904223) >>> 0;
  return seed / 4294967296;
}
for (let index = 0; index < 19000; index++) {
  paperInk.fillStyle = index % 3 ? "#7053310c" : "#fffdf142";
  paperInk.fillRect(random() * width, random() * height, .4 + random() * 1.25, .4 + random() * .8);
}
const specks = Array.from({ length: 36 }, () => [random() * width, random() * height, 1 + random() * 2, random() * tau]);

function line(ink, thickness) {
  paint.strokeStyle = ink;
  paint.lineWidth = thickness;
  paint.lineCap = "round";
  paint.stroke();
}

function wind(y, phase) {
  return ((bottom - y) / 47) * Math.sin(phase + y * .008);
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

function foliage(data, phase) {
  const [x, y, angle, length, width, broad, tint] = data;
  paint.save();
  paint.translate(x + wind(y, phase), y);
  paint.rotate(angle + .04 * Math.sin(phase + x * .04));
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

function fruit(cluster, phase) {
  const x = cluster.x + wind(cluster.y, phase);
  paint.save();
  paint.translate(x, cluster.y);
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
  const reach = length * (.32 + .68 * opening);
  const span = width * (.67 + .33 * opening);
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
  const time = Math.max(0, Math.min(1, (seconds - flower.delay) / 4.1));
  const open = .20 + .80 * time * time * (3 - 2 * time);
  const breath = Math.sin(phase + flower.x * .015);
  const { x, y, radius, palette, rings } = flower;
  paint.save();
  paint.translate(x + wind(y, phase), y);
  paint.rotate(.05 * breath + (x - 380) / 870);
  paint.scale(1, .87 + .035 * breath);
  const core = paint.createRadialGradient(-radius * .023, -radius * .025, 0, 0, 0, radius * .25);
  core.addColorStop(0, "#ecc17a");
  core.addColorStop(.63, "#a66d2e");
  core.addColorStop(1, "#886334");
  paint.fillStyle = core;
  paint.beginPath();
  paint.arc(0, 0, radius * .23 * (.64 + .36 * open), 0, tau);
  paint.fill();
  for (let layer = 0; layer < rings.length; layer++) {
    const unfolded = Math.min(1, open + layer * .038);
    for (const data of rings[layer]) {
      petal(data, layer < 3, unfolded, palettes[palette], breath * .023 * (1 - layer / 8));
    }
  }
  paint.fillStyle = "#e1ae61";
  for (let n = 0; n < 23; n++) {
    const angle = n * 2.399963;
    const rr = (radius / 11) * Math.sqrt(n / 23);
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

function render(seconds) {
  const phase = seconds * .87;
  paint.drawImage(paper, 0, 0);
  paint.save();
  paint.globalAlpha = .15;
  for (const [x, y, size, offset] of specks) {
    paint.fillStyle = "#b69554";
    paint.beginPath();
    paint.arc(x + 10 * Math.sin(phase + offset), y + 8 * Math.cos(phase + offset), size * .54, 0, tau);
    paint.fill();
  }
  paint.restore();
  paint.save();
  paint.filter = "blur(19px)";
  paint.fillStyle = "#4e432717";
  paint.beginPath();
  paint.ellipse(398, 491, 218, 110, -.54, 0, tau);
  paint.fill();
  paint.restore();
  for (const item of [...clusters, ...flowers]) stem(item, phase);
  for (const leaf of leaves) foliage(leaf, phase);
  for (const cluster of clusters) fruit(cluster, phase);
  for (const flower of flowers) blossom(flower, phase, seconds);
  ribbon();
}

let playing = !reducedMotion.matches;
let elapsed = playing ? 0 : 5.6;
let previous = 0;
let frame = 0;

function tick(now) {
  if (previous) elapsed += Math.min((now - previous) / 1000, .08);
  previous = now;
  render(elapsed);
  frame = requestAnimationFrame(tick);
}

function setPlaying(active) {
  playing = active;
  cancelAnimationFrame(frame);
  previous = 0;
  button.textContent = active ? "Duraklat" : "Oynat";
  if (active) frame = requestAnimationFrame(tick);
  else render(elapsed);
}
button.addEventListener("click", () => setPlaying(!playing));
reducedMotion.addEventListener("change", ({ matches }) => {
  if (matches) elapsed = Math.max(elapsed, 5.6);
  setPlaying(!matches);
});
document.addEventListener("visibilitychange", () => { previous = 0; });
render(elapsed);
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
