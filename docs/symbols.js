// One small 3D symbol per kind of component. Each is about 1.2 units tall and faces the camera.
import * as THREE from 'three';
import { RoundedBoxGeometry } from './vendor/RoundedBoxGeometry.js';
const PI = Math.PI;

export function symbol(name, color) {
  const g = new THREE.Group();
  const mk = (c, o) => new THREE.MeshPhysicalMaterial({ color: c, roughness: .32, metalness: .05, clearcoat: .6, clearcoatRoughness: .3, ...o });
  const A = mk(color), W = mk('#f4f8ff'), D = mk('#15203a');
  const put = (geo, m, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0) => {
    const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.rotation.set(rx, ry, rz); o.castShadow = o.receiveShadow = true; g.add(o); return o;
  };
  const box = (w, h, d, r = .04) => new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2.1, h / 2.1, d / 2.1));
  const cyl = (a, b, h, n = 40) => new THREE.CylinderGeometry(a, b, h, n), ball = r => new THREE.SphereGeometry(r, 32, 20);
  const ring = (r, t, arc = PI * 2) => new THREE.TorusGeometry(r, t, 14, 48, arc);
  const lathe = p => new THREE.LatheGeometry(p.map(([x, y]) => new THREE.Vector2(x, y)), 40);
  const solid = (pts, d = .2, hole) => {
    const s = pts instanceof THREE.Shape ? pts : new THREE.Shape(pts.map(([x, y]) => new THREE.Vector2(x, y)));
    if (hole) s.holes.push(new THREE.Path().absarc(hole[0], hole[1], hole[2], 0, PI * 2, true));
    const e = new THREE.ExtrudeGeometry(s, { depth: d, bevelEnabled: true, bevelSize: .03, bevelThickness: .03, bevelSegments: 3, curveSegments: 24 });
    e.translate(0, 0, -d / 2); return e;
  };
  const poly = (n, r, y = .62, a0 = PI / 2, r2) => Array.from({ length: r2 ? n * 2 : n }, (_, i) => {
    const a = a0 + i * PI * 2 / (r2 ? n * 2 : n), q = r2 && i % 2 ? r2 : r; return [Math.cos(a) * q, y + Math.sin(a) * q]; });
  const bar = (x1, y1, x2, y2, m, t = .13, z = 0) => put(box(Math.hypot(x2 - x1, y2 - y1) + t, t, t), m, (x1 + x2) / 2, (y1 + y2) / 2, z, 0, 0, Math.atan2(y2 - y1, x2 - x1));
  const tick = (x, y, s, z) => { bar(x - .24 * s, y, x - .06 * s, y - .18 * s, W, .11 * s, z); bar(x - .06 * s, y - .18 * s, x + .28 * s, y + .2 * s, W, .11 * s, z); };
  const page = () => { put(box(.86, 1.12, .12), W, 0, .6); for (let i = 0; i < 4; i++) put(box(i === 3 ? .34 : .6, .08, .05), A, i === 3 ? -.13 : 0, .95 - i * .2, .07); };
  const person = (x = 0) => { put(ball(.27), A, x, .97); put(lathe([[0, .62], [.2, .6], [.38, .48], [.46, .26], [.46, .04], [0, .04]]), A, x, 0); };
  let tilt = -.42;
  const S = {
    user: person,
    approve() { person(-.12); put(cyl(.25, .25, .1), D, .38, .42, .34, PI / 2); tick(.37, .42, .6, .42); },
    page,
    answer() { page(); put(cyl(.29, .29, .12), A, .38, .24, .12, PI / 2); tick(.37, .25, .72, .2); },
    browser() { put(box(1.3, 1, .14, .07), A, 0, .6); put(box(1.14, .66, .06), W, 0, .5, .07); for (const i of [0, 1, 2]) put(ball(.05), W, -.5 + i * .15, .97, .07);
      put(box(.6, .08, .04), A, -.18, .64, .11); put(box(.85, .08, .04), A, -.05, .48, .11); put(box(.4, .08, .04), A, -.28, .32, .11); },
    db() { tilt = 0; for (let i = 0; i < 3; i++) { put(cyl(.56, .56, .29), A, 0, .17 + i * .36); if (i < 2) put(cyl(.5, .5, .1), D, 0, .35 + i * .36); } },
    chip() { tilt = .25; put(box(1, .2, 1, .05), A, 0, .5); put(box(.56, .12, .56, .04), W, 0, .63); put(box(.24, .1, .24, .03), A, 0, .7);
      for (let i = 0; i < 4; i++) for (const s of [-1, 1]) { put(box(.09, .07, .2, .02), W, -.33 + i * .22, .5, s * .57); put(box(.2, .07, .09, .02), W, s * .57, .5, -.33 + i * .22); } },
    gear() { const p = []; for (let i = 0; i < 9; i++) for (const [o, r] of [[-.2, .43], [-.13, .6], [.13, .6], [.2, .43]]) { const a = (i + o * 1.25) * PI * 2 / 9; p.push([Math.cos(a) * r, .62 + Math.sin(a) * r]); } put(solid(p, .24, [0, .62, .2]), A); },
    gears() { const G = (x, y, r, a0) => { const p = []; for (let i = 0; i < 8; i++) for (const [o, q] of [[-.2, .72], [-.13, 1], [.13, 1], [.2, .72]]) { const a = a0 + (i + o * 1.25) * PI / 4; p.push([x + Math.cos(a) * r * q, y + Math.sin(a) * r * q]); } return solid(p, .2, [x, y, r * .32]); };
      put(G(-.2, .5, .46, 0), A); put(G(.42, .98, .32, .3), W); },
    search() { put(ring(.36, .09), A, -.1, .76); put(cyl(.34, .34, .03), mk('#cfeaff', { transparent: true, opacity: .45 }), -.1, .76, 0, PI / 2); bar(.2, .46, .5, .14, A, .17); },
    shield() { const s = new THREE.Shape(); s.moveTo(0, 1.22); s.quadraticCurveTo(.28, 1.04, .54, 1.03); s.quadraticCurveTo(.6, .36, 0, .02); s.quadraticCurveTo(-.6, .36, -.54, 1.03); s.quadraticCurveTo(-.28, 1.04, 0, 1.22); put(solid(s, .18), A); tick(-.02, .66, 1.1, .16); },
    lock() { put(ring(.27, .08, PI), W, 0, .72); put(box(.13, .3, .13), W, -.27, .62); put(box(.13, .3, .13), W, .27, .62); put(box(.9, .66, .34, .08), A, 0, .36); put(cyl(.1, .1, .06), D, 0, .42, .18, PI / 2); put(box(.08, .22, .06), D, 0, .3, .18); },
    check() { put(cyl(.55, .55, .18), A, 0, .62, 0, PI / 2); tick(-.02, .62, 1.35, .14); },
    stop() { put(solid(poly(8, .56, .62, PI / 8), .16), A); put(box(.68, .17, .08), W, 0, .62, .13); },
    alert() { const s = new THREE.Shape(); s.moveTo(-.6, .08); s.lineTo(.6, .08); s.lineTo(0, 1.14); s.closePath(); put(solid(s, .18), A); put(box(.13, .4, .08), D, 0, .6, .14); put(ball(.08), D, 0, .26, .15); },
    queue() { tilt = 0; for (const i of [0, 1, 2]) put(box(.38, .38, .5, .06), i === 1 ? W : A, -.46 + i * .46, .42); put(box(1.5, .08, .7), D, 0, .16); put(new THREE.ConeGeometry(.17, .28, 24), A, .1, .84, 0, 0, 0, -PI / 2); put(box(.5, .09, .09), A, -.22, .84); },
    clock() { put(cyl(.56, .56, .16), A, 0, .62, 0, PI / 2); put(cyl(.45, .45, .06), W, 0, .62, .08, PI / 2); bar(0, .62, 0, .9, D, .07, .14); bar(0, .62, .2, .54, D, .07, .14); },
    chat() { const s = new THREE.Shape(); s.moveTo(-.5, .34); s.lineTo(-.4, .34); s.lineTo(-.42, .04); s.lineTo(-.08, .34); s.lineTo(.5, .34); s.quadraticCurveTo(.64, .34, .64, .48); s.lineTo(.64, 1.02); s.quadraticCurveTo(.64, 1.16, .5, 1.16); s.lineTo(-.5, 1.16); s.quadraticCurveTo(-.64, 1.16, -.64, 1.02); s.lineTo(-.64, .48); s.quadraticCurveTo(-.64, .34, -.5, .34);
      put(solid(s, .16), A); for (const i of [-1, 0, 1]) put(ball(.09), W, i * .3, .75, .12); },
    ask() { S.chatBase(); put(ring(.15, .055, PI * 1.35), W, 0, .86, .13, 0, 0, -.35 * PI); bar(0, .7, 0, .62, W, .1, .13); put(ball(.07), W, 0, .46, .13); },
    chatBase() { put(box(1.2, .84, .22, .1), A, 0, .74); put(new THREE.ConeGeometry(.17, .4, 3), A, -.3, .22, 0, 0, 0, PI); },
    globe() { tilt = 0; put(ball(.54), A, 0, .62); for (const r of [0, PI / 2]) put(ring(.55, .025), W, 0, .62, 0, 0, r + .4); put(ring(.55, .025), W, 0, .62, 0, PI / 2); },
    antenna() { put(cyl(.05, .22, .8), W, 0, .4); put(ball(.14), A, 0, .88); for (const r of [.32, .52]) for (const s of [0, PI]) put(ring(r, .05, PI * .5), A, 0, .88, 0, 0, 0, s - PI / 4); },
    code() { put(box(1.3, .96, .14, .08), D, 0, .6); bar(-.44, .6, -.24, .8, A, .1, .1); bar(-.44, .6, -.24, .4, A, .1, .1); bar(.44, .6, .24, .8, A, .1, .1); bar(.44, .6, .24, .4, A, .1, .1); bar(-.07, .34, .07, .86, W, .1, .1); },
    graph() { const P = [[0, 1.05], [-.46, .62], [.46, .7], [-.15, .16], [.38, .2]]; for (const [a, b] of [[0, 1], [0, 2], [1, 3], [2, 3], [2, 4]]) bar(...P[a], ...P[b], W, .06); P.forEach(([x, y], i) => put(ball(i ? .16 : .2), A, x, y)); },
    dots() { tilt = 0; for (let x = 0; x < 3; x++) for (let y = 0; y < 3; y++) for (let z = 0; z < 3; z++) put(ball(.11), (x + y * 2 + z) % 3 ? A : W, -.36 + x * .36, .2 + y * .36, -.36 + z * .36); },
    funnel() { tilt = 0; put(lathe([[.05, .02], [.13, .04], [.13, .42], [.58, 1], [.58, 1.12], [.5, 1.12], [.5, 1.02], [.02, .5]]), A); for (const [x, z] of [[-.2, .1], [.18, -.1], [.1, .24]]) put(ball(.13), W, x, 1.12, z); },
    merge() { tilt = 0; for (let i = 0; i < 3; i++) put(box(.86, .16, .86), i === 1 ? W : A, 0, .22 + i * .36, 0, 0, PI / 4); },
    trophy() { put(solid(poly(5, .6, .62, PI / 2, .26), .2), A); },
    bars() { tilt = 0; [.45, .8, 1.15, .65].forEach((h, i) => put(box(.24, h, .4), i === 2 ? W : A, -.45 + i * .3, h / 2 + .02)); },
    trace() { [[-.3, .7, 1.02], [-.05, .6, .76], [.2, .5, .5], [.32, .56, .24]].forEach(([x, w, y], i) => put(box(w, .17, .2), i % 2 ? W : A, x, y)); },
    gauge() { put(ring(.52, .1, PI), A, 0, .36); put(cyl(.13, .13, .16), W, 0, .36, 0, PI / 2); bar(0, .36, .26, .72, W, .08, .06); put(box(1.24, .12, .24), A, 0, .2); },
    bulb() { tilt = -.1; put(ball(.42), A, 0, .8); put(cyl(.22, .19, .14), W, 0, .34); put(cyl(.18, .16, .12), D, 0, .21); put(cyl(.15, .08, .1), W, 0, .1); },
    helm() { put(ring(.42, .075), A, 0, .62); put(cyl(.13, .13, .16), W, 0, .62, 0, PI / 2); for (let i = 0; i < 7; i++) { const a = PI / 2 + i * PI * 2 / 7; bar(Math.cos(a) * .14, .62 + Math.sin(a) * .14, Math.cos(a) * .56, .62 + Math.sin(a) * .56, A, .07); } },
    cubes() { tilt = 0; for (const [x, y, z] of [[-.27, 0, .27], [.27, 0, .27], [-.27, 0, -.27], [.27, 0, -.27], [0, 1, 0]]) put(box(.48, .48, .48, .06), y ? W : A, x, .28 + y * .52, z); },
    hash() { bar(-.22, .12, -.1, 1.12, A, .14); bar(.14, .12, .26, 1.12, A, .14); bar(-.5, .42, .46, .42, W, .13); bar(-.42, .82, .54, .82, W, .13); },
    tag() { put(solid([[-.6, .3], [.2, .3], [.6, .64], [.2, .98], [-.6, .98]], .16, [.24, .64, .1]), A); put(box(.48, .08, .05), W, -.26, .76, .12); put(box(.34, .08, .05), W, -.33, .54, .12); },
    drop() { tilt = 0; put(lathe([[0, .04], [.25, .1], [.42, .3], [.4, .52], [.22, .84], [0, 1.2]]), A); put(ball(.08), W, -.2, .42, .34); },
    bolt() { put(solid([[.1, 1.22], [-.42, .52], [-.06, .52], [-.16, .02], [.42, .76], [.04, .76]], .2), A); },
    calc() { put(box(.9, 1.16, .16, .07), A, 0, .6); put(box(.68, .26, .06), D, 0, .95, .09); for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) put(box(.17, .15, .08), W, -.25 + c * .25, .64 - r * .22, .1); },
    planet() { tilt = 0; put(ball(.38), A, 0, .64); put(ring(.6, .045), W, 0, .64, 0, PI / 2 - .35, .25); put(ball(.1), W, .55, .84, .2); },
    door() { put(box(.2, 1.05, .3), A, -.48, .54); put(box(.2, 1.05, .3), A, .48, .54); put(box(1.3, .2, .34), A, 0, 1.12); bar(-.26, .5, .1, .5, W, .1, .1); put(new THREE.ConeGeometry(.17, .28, 24), W, .2, .5, .1, 0, 0, -PI / 2); },
    train() { tilt = -.15; put(cyl(.07, .07, 1.3), W, 0, .6, 0, 0, 0, PI / 2); for (const s of [-1, 1]) { put(cyl(.42, .42, .16), A, s * .4, .6, 0, 0, 0, PI / 2); put(cyl(.28, .28, .14), A, s * .56, .6, 0, 0, 0, PI / 2); } },
    loop() { put(ring(.42, .1, PI * 1.6), A, 0, .62, 0, 0, 0, .3); put(new THREE.ConeGeometry(.22, .36, 24), A, .42, .56, 0, 0, 0, .1); put(ball(.13), W, 0, .62); },
    agent() { put(box(.98, .74, .56, .14), A, 0, .52); for (const s of [-1, 1]) { put(ball(.1), W, s * .22, .6, .28); put(box(.12, .3, .26), W, s * .54, .5); } put(box(.42, .07, .05), D, 0, .34, .29); put(cyl(.035, .035, .24), W, 0, 1); put(ball(.09), A, 0, 1.15); tilt = -.25; },
  };
  S[name](); g.rotation.x = tilt; return g;
}
