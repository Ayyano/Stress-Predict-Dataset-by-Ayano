// Standalone documentation showcase. Separate from the production app:
// reads no data, calls no API, makes no medical claims. Synthetic-data
// disclaimer lives on the page itself.
const stage = document.getElementById("stage");
const fallback = document.getElementById("fallback");
const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

let THREE;
try {
  THREE = await import("three");
} catch {
  stage.hidden = true;
  fallback.hidden = false;
  throw new Error("Three.js CDN module unavailable");
}

const COLORS = { teal: 0x2dd4bf, blue: 0x60a5fa, violet: 0xa78bfa, warm: 0xfaf6ef };
const SIGNALS = [
  ["HR", COLORS.teal], ["RR", COLORS.blue], ["EDA", COLORS.violet],
  ["TEMP", COLORS.teal], ["PSS", COLORS.blue], ["STAI", COLORS.violet],
];

const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
stage.appendChild(renderer.domElement);

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(50, 1, 0.1, 100);
camera.position.set(0, 2.4, 11);

scene.add(new THREE.AmbientLight(COLORS.warm, 0.7));
const key = new THREE.PointLight(COLORS.teal, 60);
key.position.set(5, 6, 6);
scene.add(key);

// --- particle ECG waveform -------------------------------------------------
function ecgY(x) {
  const t = ((x % 4) + 4) % 4; // one beat every 4 units
  if (t < 0.9) return 0.06 * Math.sin(t * 7);
  if (t < 1.05) return -0.35 * (t - 0.9) / 0.15;
  if (t < 1.3) return -0.35 + 2.1 * (t - 1.05) / 0.25;
  if (t < 1.55) return 1.75 - 2.3 * (t - 1.3) / 0.25;
  if (t < 1.85) return -0.55 + 0.55 * (t - 1.55) / 0.3;
  if (t < 2.7) return 0.28 * Math.sin((t - 1.85) / 0.85 * Math.PI);
  return 0;
}

const N = 2600;
const positions = new Float32Array(N * 3);
const colors = new Float32Array(N * 3);
const palette = [new THREE.Color(COLORS.teal), new THREE.Color(COLORS.blue), new THREE.Color(COLORS.violet)];
for (let i = 0; i < N; i++) {
  const x = -7 + (i / N) * 14 + (Math.random() - 0.5) * 0.05;
  positions.set([x, ecgY(x) + (Math.random() - 0.5) * 0.07, (Math.random() - 0.5) * 0.5], i * 3);
  const c = palette[Math.floor(((x + 7) / 14) * 3) % 3];
  colors.set([c.r, c.g, c.b], i * 3);
}
const ecgGeo = new THREE.BufferGeometry();
ecgGeo.setAttribute("position", new THREE.BufferAttribute(positions, 3));
ecgGeo.setAttribute("color", new THREE.BufferAttribute(colors, 3));
const ecg = new THREE.Points(ecgGeo, new THREE.PointsMaterial({
  size: 0.055, vertexColors: true, transparent: true, opacity: 0.95, depthWrite: false,
}));
scene.add(ecg);

// faint cohort-square floor (6 cohorts x 100, decorative)
const floor = new THREE.Group();
for (let i = 0; i < 24; i++) {
  for (let j = 0; j < 6; j++) {
    const m = new THREE.Mesh(
      new THREE.PlaneGeometry(0.34, 0.34),
      new THREE.MeshBasicMaterial({ color: palette[(i + j) % 3], transparent: true, opacity: 0.16 }),
    );
    m.rotation.x = -Math.PI / 2;
    m.position.set(-6.9 + i * 0.6, -2.1, -1.5 + j * 0.6);
    floor.add(m);
  }
}
scene.add(floor);

// --- orbiting signal nodes with text sprites -------------------------------
function labelSprite(text, color) {
  const c = document.createElement("canvas");
  c.width = 256; c.height = 128;
  const g = c.getContext("2d");
  g.font = "800 56px ui-monospace, Menlo, Consolas, monospace";
  g.textAlign = "center"; g.textBaseline = "middle";
  g.fillStyle = "#" + new THREE.Color(color).getHexString();
  g.fillText(text, 128, 64);
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), transparent: true }));
  sp.scale.set(1.5, 0.75, 1);
  return sp;
}

const orbit = new THREE.Group();
SIGNALS.forEach(([name, color], i) => {
  const a = (i / SIGNALS.length) * Math.PI * 2;
  const node = new THREE.Group();
  node.add(new THREE.Mesh(
    new THREE.IcosahedronGeometry(0.17, 1),
    new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: 0.55, roughness: 0.3 }),
  ));
  const label = labelSprite(name, color);
  label.position.y = 0.48;
  node.add(label);
  node.position.set(Math.cos(a) * 5.4, Math.sin(a * 2) * 0.7 + 0.6, Math.sin(a) * 2.6);
  orbit.add(node);
});
scene.add(orbit);

const ring = new THREE.Mesh(
  new THREE.TorusGeometry(5.4, 0.012, 8, 160),
  new THREE.MeshBasicMaterial({ color: COLORS.blue, transparent: true, opacity: 0.35 }),
);
ring.rotation.x = Math.PI / 2.35;
ring.position.y = 0.6;
scene.add(ring);

// --- interaction: drag orbit + wheel zoom (no external controls dep) -------
let yaw = 0, pitch = 0.22, dist = 11, dragging = false, px = 0, py = 0;
stage.addEventListener("pointerdown", (e) => { dragging = true; px = e.clientX; py = e.clientY; stage.setPointerCapture(e.pointerId); });
stage.addEventListener("pointermove", (e) => {
  if (!dragging) return;
  yaw += (e.clientX - px) * 0.005;
  pitch = THREE.MathUtils.clamp(pitch + (e.clientY - py) * 0.004, -0.5, 1.1);
  px = e.clientX; py = e.clientY;
});
stage.addEventListener("pointerup", () => { dragging = false; });
stage.addEventListener("wheel", (e) => {
  e.preventDefault();
  dist = THREE.MathUtils.clamp(dist + e.deltaY * 0.01, 6.5, 16);
}, { passive: false });

function resize() {
  const w = stage.clientWidth, h = stage.clientHeight;
  renderer.setSize(w, h);
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
}
new ResizeObserver(resize).observe(stage);
resize();

const clock = new THREE.Clock();
function frame() {
  const t = clock.getElapsedTime();
  if (!reduced) {
    orbit.rotation.y = t * 0.22;
    ecg.position.y = Math.sin(t * 1.6) * 0.08;
    ecg.material.opacity = 0.82 + Math.sin(t * 2.4) * 0.13;
    if (!dragging) yaw += 0.0016;
  }
  camera.position.set(Math.sin(yaw) * Math.cos(pitch) * dist, Math.sin(pitch) * dist + 0.6, Math.cos(yaw) * Math.cos(pitch) * dist);
  camera.lookAt(0, 0.3, 0);
  renderer.render(scene, camera);
  requestAnimationFrame(frame);
}
frame();
