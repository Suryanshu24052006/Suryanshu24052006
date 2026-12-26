import * as THREE from 'three';
import { OrbitControls } from './vendor/OrbitControls.js';
import { RoundedBoxGeometry } from './vendor/RoundedBoxGeometry.js';

export const KINDS = {
  input: ['#9fb3c8', 'Input'], step: ['#3b82f6', 'Processing step'], store: ['#f5a524', 'Data store'],
  model: ['#a472f5', 'Core engine'], gate: ['#f4657a', 'Check'], stop: ['#6b7688', 'Stopped'], out: ['#2fcf8f', 'Output'],
};
const DX = 3.5, DZ = 5.1, BG = '#0d1424';
const HEIGHT = { input: .45, step: 1, store: 1.05, model: 1.15, gate: 1.4, stop: .45, out: .8 };

function block(kind) {
  const g = new THREE.Group(), h = HEIGHT[kind];
  const mat = new THREE.MeshStandardMaterial({ color: KINDS[kind][0], roughness: .38, metalness: .12 });
  const add = (geo, y, m = mat) => { const o = new THREE.Mesh(geo, m); o.position.y = y; o.castShadow = o.receiveShadow = true; g.add(o); return o; };
  if (kind === 'store') {
    for (let i = 0; i < 3; i++) add(new THREE.CylinderGeometry(.68, .68, .3, 48), .15 + i * .37);
  } else if (kind === 'model') {
    for (let i = 0; i < 3; i++) add(new RoundedBoxGeometry(1.4, .3, 1.4, 4, .08), .15 + i * .42);
  } else if (kind === 'gate') {
    add(new THREE.CylinderGeometry(.72, .78, .16, 6), .08);
    add(new THREE.OctahedronGeometry(.56), .86).rotation.y = Math.PI / 5;
  } else if (kind === 'out') {
    add(new THREE.CylinderGeometry(.75, .75, .16, 48), .08);
    add(new THREE.SphereGeometry(.45, 40, 24), .55);
  } else add(new RoundedBoxGeometry(1.45, h, 1.25, 4, .1), h / 2);
  return g;
}

function textSprite(title, sub, small) {
  const S = 128, c = document.createElement('canvas'), x = c.getContext('2d');
  const f1 = `600 ${(small ? .3 : .4) * S}px "Segoe UI", system-ui, sans-serif`, f2 = `400 ${.31 * S}px "Segoe UI", system-ui, sans-serif`;
  x.font = f1; let w = x.measureText(title).width; x.font = f2; w = Math.max(w, x.measureText(sub || '').width);
  c.width = w + .24 * S; c.height = (sub ? .98 : small ? .46 : .58) * S;
  x.fillStyle = 'rgba(13,20,36,.8)'; x.beginPath(); x.roundRect(0, 0, c.width, c.height, .12 * S); x.fill();
  x.textAlign = 'center'; x.textBaseline = 'middle';
  x.font = f1; x.fillStyle = small ? '#8fe3ff' : '#fff'; x.fillText(title, c.width / 2, (small ? .23 : .3) * S);
  if (sub) { x.font = f2; x.fillStyle = '#b9c7da'; x.fillText(sub, c.width / 2, .71 * S); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: t, depthTest: false, transparent: true, toneMapped: false }));
  s.scale.set(c.width / S, c.height / S, 1); s.renderOrder = 10; s.center.set(.5, 0);
  return s;
}

export function createScene(canvas, { still = false } = {}) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: still });
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.15;
  const scene = new THREE.Scene(); scene.background = new THREE.Color(BG);
  const camera = new THREE.PerspectiveCamera(14, 2, .1, 200);
  scene.add(new THREE.HemisphereLight('#dbe8ff', '#1a2440', 1.5));
  const sun = new THREE.DirectionalLight('#fff', 2.6); sun.position.set(-7, 14, 8); sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048); sun.shadow.radius = 5; sun.shadow.bias = -.0005;
  Object.assign(sun.shadow.camera, { left: -14, right: 14, top: 12, bottom: -12, near: 1, far: 45 }); scene.add(sun);
  const controls = new OrbitControls(camera, canvas);
  controls.enablePan = false; controls.enableZoom = false; controls.maxPolarAngle = 1.4; controls.enableDamping = true;
  controls.minAzimuthAngle = -1.2; controls.maxAzimuthAngle = 1.2;

  let world, dots = [], pts = [];
  function show(p) {
    if (world) { scene.remove(world); world.traverse(o => { o.geometry?.dispose(); o.material?.map?.dispose(); o.material?.dispose(); }); }
    world = new THREE.Group(); dots = []; pts = []; scene.add(world);
    const N = Object.values(p.nodes), cs = N.map(n => n[1]), rs = N.map(n => n[2]);
    const cx = (Math.min(...cs) + Math.max(...cs)) / 2, cz = (Math.min(...rs) + Math.max(...rs)) / 2;
    const W = c => (c - cx) * DX, Z = r => (r - cz) * DZ;
    const fw = (Math.max(...cs) - Math.min(...cs)) * DX + 3.4, fd = (Math.max(...rs) - Math.min(...rs)) * DZ + 2.8;
    const floor = new THREE.Mesh(new RoundedBoxGeometry(fw, .3, fd, 4, .14), new THREE.MeshStandardMaterial({ color: '#1b2742', roughness: .85 }));
    floor.position.y = -.16; floor.receiveShadow = true; world.add(floor);
    for (const [kind, c, r, title, sub] of N) {
      const b = block(kind); b.position.set(W(c), 0, Z(r)); world.add(b);
      const s = textSprite(title, sub); s.position.set(W(c), HEIGHT[kind] + .22, Z(r)); world.add(s);
      for (const [dx, y, dz] of [[-1.5, 0, 1], [1.5, 0, 1], [-1.5, HEIGHT[kind] + 1.25, 0], [1.5, HEIGHT[kind] + 1.25, 0]]) pts.push(new THREE.Vector3(W(c) + dx, y, Z(r) + dz));
    }
    for (const [a, b, o = {}] of p.edges) edge(p.nodes[a], p.nodes[b], o, W, Z);
    fit();
  }
  function edge(A, B, o, W, Z) {
    const v = (x, y, z) => new THREE.Vector3(x, y, z), ax = W(A[1]), az = Z(A[2]), bx = W(B[1]), bz = Z(B[2]), R = .9, y = .07;
    // A label stands behind its block, so paths on that side stop short of it.
    const top = n => .9 * (HEIGHT[n[0]] + .22) + (n[4] ? 1.32 : .78) + .3;
    const path = new THREE.CurvePath(); let P;
    if (o.loop) {
      path.add(new THREE.QuadraticBezierCurve3(v(ax - .5, y, az + .8), v((ax + bx) / 2, y, az + 2.1), v(bx + .5, y, bz + .85)));
      P = [v((ax + bx) / 2, 0, az + 1.5)];
    } else {
      const sx = Math.sign(bx - ax), sz = Math.sign(bz - az);
      if (A[2] === B[2]) P = [v(ax + sx * R, y, az), v(bx - sx * R, y, bz)];
      else if (A[1] === B[1]) P = sz > 0 ? [v(ax, y, az + R), v(bx, y, bz - top(B))] : [v(ax, y, az - top(A)), v(bx, y, bz + R)];
      else if (o.drop) { const m = az + 1.4; P = [v(ax, y, az + R), v(ax, y, m), v(bx, y, m), v(bx, y, bz - top(B))]; }
      else { const m = o.mid !== undefined ? W(o.mid) : (ax + bx) / 2; P = [v(ax + Math.sign(m - ax) * R, y, az), v(m, y, az), v(m, y, bz), v(bx + Math.sign(m - bx) * R, y, bz)]; }
      let last = P[0];
      for (let i = 1; i < P.length; i++) {
        if (i === P.length - 1) { path.add(new THREE.LineCurve3(last, P[i])); break; }
        const q = Math.min(.35, P[i].distanceTo(P[i - 1]) / 2, P[i].distanceTo(P[i + 1]) / 2);
        const i1 = P[i].clone().lerp(P[i - 1], q / P[i].distanceTo(P[i - 1])), o1 = P[i].clone().lerp(P[i + 1], q / P[i].distanceTo(P[i + 1]));
        path.add(new THREE.LineCurve3(last, i1)); path.add(new THREE.QuadraticBezierCurve3(i1, P[i], o1)); last = o1;
      }
    }
    const mat = new THREE.MeshStandardMaterial({ color: '#6fd3f5', emissive: '#2aa6d6', emissiveIntensity: .55, roughness: .5 });
    const tube = new THREE.Mesh(new THREE.TubeGeometry(path, 90, .055, 10), mat); world.add(tube);
    const end = path.getPointAt(1), dir = path.getTangentAt(1);
    const cone = new THREE.Mesh(new THREE.ConeGeometry(.19, .42, 20), mat);
    cone.position.copy(end); cone.quaternion.setFromUnitVectors(v(0, 1, 0), dir); cone.castShadow = true; world.add(cone);
    if (o.label) { const m = o.loop ? P[0] : path.getPointAt(.5), s = textSprite(o.label, '', true); s.position.set(m.x, .2, m.z); world.add(s); }
    const n = Math.max(1, Math.round(path.getLength() / 2.4));
    for (let i = 0; i < n; i++) {
      const d = new THREE.Mesh(new THREE.SphereGeometry(.12, 16, 12), new THREE.MeshBasicMaterial({ color: '#e8fbff', toneMapped: false }));
      d.userData = { path, t: (i + .5) / n, v: 1.3 / path.getLength() }; d.position.copy(path.getPointAt(d.userData.t)); world.add(d); dots.push(d);
    }
  }
  // Move the camera back until every block and label is inside the frame, then centre them.
  function fit() {
    const w = canvas.clientWidth, h = canvas.clientHeight; if (!w || !h || !pts.length) return;
    renderer.setSize(w, h, false); renderer.setPixelRatio(still ? 2 : Math.min(devicePixelRatio, 2));
    camera.aspect = w / h; camera.updateProjectionMatrix();
    const dir = new THREE.Vector3(-.14, 1.12, 1).normalize(), target = new THREE.Vector3(); let dist = 50;
    for (let k = 0; k < 12; k++) {
      camera.position.copy(target).addScaledVector(dir, dist); camera.lookAt(target); camera.updateMatrixWorld();
      const q = pts.map(p => p.clone().project(camera)), X = q.map(p => p.x), Y = q.map(p => p.y);
      const mx = (Math.min(...X) + Math.max(...X)) / 2, my = (Math.min(...Y) + Math.max(...Y)) / 2;
      const hy = Math.tan(camera.fov * Math.PI / 360) * dist, e = camera.matrixWorld.elements;
      target.addScaledVector(new THREE.Vector3(e[0], e[1], e[2]), mx * hy * camera.aspect).addScaledVector(new THREE.Vector3(e[4], e[5], e[6]), my * hy);
      dist *= Math.max((Math.max(...X) - Math.min(...X)) / 1.9, (Math.max(...Y) - Math.min(...Y)) / 1.88);
    }
    controls.target.copy(target); camera.position.copy(target).addScaledVector(dir, dist); controls.update();
  }
  const calm = still || matchMedia('(prefers-reduced-motion: reduce)').matches; let prev = 0;
  function frame(now) {
    const dt = Math.min(.05, (now - prev) / 1000); prev = now;
    if (!calm) for (const d of dots) { const u = d.userData; u.t = (u.t + u.v * dt) % 1; d.position.copy(u.path.getPointAt(u.t)); }
    controls.update(); renderer.render(scene, camera);
    if (!still) requestAnimationFrame(frame);
  }
  if (!still) { new ResizeObserver(fit).observe(canvas); requestAnimationFrame(frame); }
  return { show, reset: fit, render: () => frame(0) };
}
