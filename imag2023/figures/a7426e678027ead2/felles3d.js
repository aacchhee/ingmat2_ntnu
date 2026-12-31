// The board lives in its own frame so that the pinned GL3D build can coexist
// with other JSXGraph versions. Both views use the same model in world units.
import { chart, panel, slider, button, samples, axes, fmt, ink, rust, teal } from "./charts.js";
import { mountProbe } from "./jsxgraph3d/probe.js";

const { sin, cos, sqrt, abs, PI } = Math;
const range = [-1, -0.5, 0, 0.5, 1];
const positive = [0, 0.5, 1, 1.5, 2];
const symmetric = [-2, -1, 0, 1, 2];
const dashed = [7, 5];

function plot(c, xs, ys, xlabel, ylabel) {
  const xy = (x, y) => [
    60 + 270 * (x - xs[0]) / (xs.at(-1) - xs[0]),
    230 - 190 * (y - ys[0]) / (ys.at(-1) - ys[0])
  ];
  axes(c, xy, xs, ys, xlabel, ylabel);
  return xy;
}

const scenes = {
  level: {
    title: "Nivåkurver i skålen",
    surface: "Skål og plan ved vannhøyden",
    profile: "Vannkanten sett ovenfra",
    legend: "Den stiplede linjen viser radiusen.",
    controls: [["Vannhøyde i centimeter", "c", 1, 0, 4, 0.1, n => fmt(n) + " cm"]],
    domain: [-2, 2], height: [0, 4], unit: "cm",
    model(c) {
      const r = sqrt(c);
      const edge = samples(t => [r*cos(t), r*sin(t), c], 0, 2*PI);
      return {
        f: (x, y) => x*x + y*y,
        overlay: () => c, key: c,
        paths: [edge], mark: [r, 0, c],
        text: c ? `Ved høyde ${fmt(c)} cm er nivåkurven en sirkel med radius ${fmt(r)} cm.`
          : "Ved høyde 0 cm er nivåmengden ett punkt, bunnen i (0, 0).",
        draw(c) {
          // The scales must agree for a circle to look circular.
          const xy = (x, y) => [184 + 49*x, 135 - 49*y];
          axes(c, xy, symmetric, symmetric, "x (cm)", "y (cm)");
          c.line(edge.map(([x,y]) => xy(x,y)), rust, 3);
          c.line([xy(0,0), xy(r,0)], ink, 2.5, dashed);
          c.dot(xy(0,0), ink, 4);
          c.dot(xy(r,0));
        }
      };
    }
  },

  slope: {
    title: "Retningsderivert i terrenget",
    surface: "Gangretning fra (1, 1)",
    profile: "Høyde langs gangretningen",
    legend: "Den stiplede linjen er tangenten. Høydeaksen er forstørret.",
    controls: [["Retningsvinkel i grader", "θ", 0, 0, 360, 1, n => fmt(n) + "°"]],
    domain: [0, 2], height: [9.7, 10.1], unit: "m", azimuth: 2.6,
    model(angle) {
      const u = cos(angle*PI/180), v = sin(angle*PI/180);
      const f = (x,y) => 10 - 0.03*x*x - 0.04*y*y;
      const slope = -0.06*u - 0.08*v;
      const along = s => f(1+s*u, 1+s*v);
      const tangent = s => f(1,1) + slope*s;
      const path = h => samples(s => [1+s*u, 1+s*v, h(s)], -1, 1);
      return {
        f, paths: [path(along), path(tangent)], mark: [1,1,f(1,1)],
        arrow: [1+u, 1+v, tangent(1)],
        text: `Retning (${fmt(u)}; ${fmt(v)}). Høyde i startpunktet ${fmt(f(1,1))} m. Stigning ${fmt(slope)} m/m, altså ${fmt(100*slope)} %.`,
        draw(c) {
          const xy = plot(c, range, [9.75, 9.8, 9.85, 9.9, 9.95, 10, 10.05], "s (m)", "h (m)");
          c.line(samples(s => xy(s, along(s)), -1, 1), teal, 3);
          c.line([-1,1].map(s => xy(s, tangent(s))), rust, 2.5, dashed);
          c.dot(xy(0, f(1,1)), ink);
        }
      };
    }
  },

  extrema: {
    title: "Kritisk punkt i origo",
    surface: "z = ax² + cy²",
    profile: "Snitt gjennom origo",
    legend: "Heltrukket kurve følger x-aksen. Stiplet kurve følger y-aksen.",
    controls: [
      ["Koeffisient a foran x²", "a", 1, -2, 2, 0.5],
      ["Koeffisient c foran y²", "c", -1, -2, 2, 0.5]
    ],
    domain: [-1, 1], height: [-2, 2],
    model(a, c) {
      const f = (x,y) => a*x*x + c*y*y;
      const result = a*c < 0 ? "Origo er et sadelpunkt."
        : a*c > 0 ? "Origo er et strengt " + (a > 0 ? "minimumspunkt." : "maksimumspunkt.")
        : !a && !c ? "Flaten er flat. Alle punkter er både minimums- og maksimumspunkter."
        : `Hele ${a ? "y" : "x"}-aksen består av ${a+c > 0 ? "minimumspunkter" : "maksimumspunkter"}.`;
      return {
        f, key: a + "," + c, mark: [0,0,0],
        paths: [samples(t => [t,0,f(t,0)], -1, 1), samples(t => [0,t,f(0,t)], -1, 1)],
        text: `På diagonalen i H står ${fmt(2*a)} og ${fmt(2*c)}. Δ = ${fmt(4*a*c)}. ${result}`,
        draw(canvas) {
          const xy = plot(canvas, range, symmetric, "x eller y", "z");
          canvas.line(samples(t => xy(t, f(t,0)), -1, 1), teal, 3.5);
          canvas.line(samples(t => xy(t, f(0,t)), -1, 1), rust, 3, dashed);
          canvas.dot(xy(0,0), ink);
        }
      };
    }
  },

  taylor: {
    title: "Taylorpolynom for halvkula",
    surface: "Halvkule og tilnærming",
    profile: "Snitt langs x = y",
    legend: "Stiplet kurve viser polynomet. Den mørke prikken markerer utviklingspunktet.",
    controls: [
      ["Utviklingspunktet (a, a)", "a", 0, 0, 2, 0.1],
      ["Punktet (x, x)", "x", 1, 0, 2, 0.1],
      ["Orden på Taylorpolynomet", "Orden", 1, 1, 2, 1]
    ],
    domain: [0, 2], height: [0, 4], azimuth: 0.6,
    model(a, x, degree) {
      const f = (x,y) => sqrt(9 - x*x - y*y);
      const z = f(a,a);
      const p = (x,y) => {
        const h = x-a, k = y-a;
        const linear = z - a*(h+k)/z;
        if (degree === 1) return linear;
        return linear - (h*h + k*k)/(2*z) - a*a*(h+k)**2/(2*z**3);
      };
      const exact = f(x,x), estimate = p(x,x);
      const error = abs(exact - estimate);
      const errorText = error > 0 && error < 0.00005 ? "mindre enn 0,00005" : fmt(error);
      const path = g => samples(t => [t,t,g(t,t)], 0, 2);
      return {
        f, overlay: p, key: a + "," + degree,
        paths: [path(f), path(p)], mark: [a,a,z],
        gap: [[x,x,exact], [x,x,estimate]],
        text: `Utviklingspunkt (${fmt(a)}; ${fmt(a)}). I (${fmt(x)}; ${fmt(x)}) er f = ${fmt(exact)} og P${degree === 1 ? "₁" : "₂"} = ${fmt(estimate)}. Absolutt feil er ${errorText}.`,
        draw(c) {
          // Near the rim the polynomial can leave the 3D box. Fit the
          // complete diagonal section, including the evaluation point.
          const values = samples(t => p(t,t), 0, 2);
          const lo = Math.min(0, ...values), hi = Math.max(3, ...values);
          const step = [0.5, 1, 2, 5, 10].find(s => (hi-lo)/s <= 6);
          const ticks = [];
          for (let y = Math.floor(lo/step)*step; y <= Math.ceil(hi/step)*step; y += step) ticks.push(y);
          const xy = plot(c, positive, ticks, "x = y", "z");
          c.line(samples(t => xy(t, f(t,t)), 0, 2), teal, 3);
          c.line(samples(t => xy(t, p(t,t)), 0, 2), rust, 2.5, dashed);
          c.line([xy(x,exact), xy(x,estimate)], ink, 2);
          c.dot(xy(x,estimate));
          c.dot(xy(x,exact), teal);
          c.dot(xy(a,z), ink);
        }
      };
    }
  }
};

function initBoard(frame, { box3D, boxAspect, azimuth = -0.55, elevation = 0.52, extent = 1.85 }, build) {
  const { JXG, document } = frame.contentWindow;
  const board = JXG.JSXGraph.initBoard("board", {
    boundingbox: [-extent, extent, extent, -extent], axis: false,
    registerEvents: false, showNavigation: false, showCopyright: false,
    pan: { enabled: false }, zoom: { enabled: false }
  });
  const view = JXG.GL3D.createSurfaceView(board, {
    box3D, boxAspect, camera: { azimuth, elevation }
  });
  board.suspendUpdate();
  const axes3D = build(view, JXG.GL3D);
  board.unsuspendUpdate();
  // Leave room for the units below the middle ticks on x and y.
  if (axes3D) {
    for (const name of axes3D.names.slice(0, 2)) name.rendNode.style.transform = "translateY(10px)";
  }

  const box = document.getElementById("board");
  box.removeAttribute("tabindex");
  let angle = azimuth;
  function rotate(delta) {
    // View3D uses az = π − azimuth. Keep the near side moving with
    // the pointer and the rotation buttons, as in the surface explorer.
    angle = delta === undefined ? azimuth : angle - delta;
    const { az, el } = JXG.GL3D.toViewAngles({ azimuth: angle, elevation });
    view.setView(az, el);
  }
  let last;
  box.onpointerdown = e => {
    if (!e.isPrimary || e.button !== 0) return;
    box.setPointerCapture(e.pointerId);
    last = e.clientX;
  };
  box.onpointermove = e => {
    if (!box.hasPointerCapture(e.pointerId) || !e.isPrimary) return;
    rotate((e.clientX-last)*PI/box.clientWidth);
    last = e.clientX;
  };
  return { board, rotate };
}

function attachBoard(frame, options, build) {
  let spatial;
  // Quarto tabs can start at width zero. Wait for layout before creating
  // the view and keep its SVG axes and GL canvas aligned after a resize.
  frame.onload = () => {
    const resize = new ResizeObserver(() => {
      const w = frame.clientWidth, h = frame.clientHeight;
      if (!w || !h) return;
      if (!spatial) spatial = initBoard(frame, options, build);
      else spatial.board.resizeContainer(w, h, true);
    });
    resize.observe(frame);
  };
  frame.src = new URL("./jsxgraph3d/board.html", import.meta.url);
  return {
    rotate: delta => spatial?.rotate(delta),
    update: () => spatial?.board.update()
  };
}

function addGraph(view, gl, scene, model) {
  const { domain, height, unit } = scene;
  view.create("glbox3d", [], { grid: 4 });
  const [lo, hi] = height;
  const surface = view.create("glsurface3d", [(x,y) => model().f(x,y), domain, domain], {
    resolution: 64, zClip: height, dataKey: () => model().overlay ? 0 : model().key,
    colorMap: (_x,_y,z) => {
      const t = Math.max(0, Math.min(1, (z-lo)/(hi-lo)));
      return [90 + 66*t, 150 + 74*t, 185 + 20*t];
    },
    wire: { lines: 12, strength: 0.28 }, wireframe: { lines: 12, strokeColor: teal }
  });
  if (model().overlay) {
    view.create("glsurface3d", [(x,y) => model().overlay(x,y), domain, domain], {
      resolution: 40, zClip: height, dataKey: () => model().key,
      colorMap: "#ef9a54", fillOpacity: 0.48, occluder: false, polygonOffset: -1,
      wire: { lines: 8 }, wireframe: { lines: 8, strokeColor: rust }
    });
  }
  // A section lies on the surface. Compare mesh coordinates there to avoid
  // self-occlusion. Tangents, approximations and distances need the depth test.
  const onSurface = { on: surface, uv: s => s.p.slice(0,2) };
  const behind = { dash: [5,4], width: 0.75, opacity: 0.68 };
  const free = { bias: 0.00015 };
  model().paths.forEach((_, i) => {
    // The second curve already uses dashes to identify it. Keep that pattern
    // and use the renderer's thinner, fainter stroke for its hidden parts.
    const where = i === 0 || scene === scenes.extrema ? onSurface : free;
    view.create("polyline3d", [() => model().paths[i]], {
      strokeColor: i || model().paths.length === 1 ? rust : teal,
      strokeWidth: 3, dash: i ? dashed : 0, zClip: height, halo: true,
      occlusion: i ? where : { ...where, ...behind }
    });
  });
  if (model().arrow) {
    view.create("arrow3d", [() => model().mark, () => model().arrow], {
      strokeColor: rust, strokeWidth: 2, headSize: 8, occlusion: { ...free, ...behind }
    });
  }
  // Point3D prepends a homogeneous coordinate to its input. Give each
  // point a copy to keep the shared arrow and polyline coordinates intact.
  function point(coords, color, size) {
    const marker = view.create("point3d", [() => coords().slice()], {
      name: "", fixed: true, withLabel: false, size, strokeColor: "white", fillColor: color,
      gradient: "none"
    });
    // Native points opt into the same depth test as the section.
    gl.occlude(marker, {
      on: surface, uv: () => coords().slice(0,2),
      hiddenFill: "none", hiddenStroke: color, hiddenStrokeWidth: 2, opacity: 1
    });
  }
  if (model().gap) {
    view.create("polyline3d", [() => model().gap], {
      strokeColor: ink, strokeWidth: 2, zClip: height, halo: true, occlusion: { ...free, ...behind }
    });
    point(() => model().gap[0], teal, 3);
  }
  point(() => model().mark, ink, 4);
  return gl.createBoxAxes(view, {
    names: ["x","y",scene === scenes.slope ? "h" : "z"].map(n => unit ? n + " (" + unit + ")" : n),
    fmt, nameStyle: { fontSize: 13 }, labelStyle: { fontSize: 12, strokeColor: ink }
  });
}

function mount(root) {
  const scene = scenes[root.dataset.felles3d];
  const read = panel(root, scene.title);
  const left = document.createElement("div");
  const frame = document.createElement("iframe");
  frame.title = scene.surface;
  frame.style.cssText = "display:block;width:100%;max-width:420px;aspect-ratio:1;margin:auto;border:none";
  left.append(scene.surface, frame);
  root.querySelector(".views").append(left);
  const profile = chart(root, scene.profile, scene.legend);
  const legend = document.createElement("div");
  legend.style.cssText = "padding:0 .75rem .6rem;font-size:.9rem;font-weight:400";
  legend.textContent = scene.legend;
  profile.canvas.after(legend);

  let model, spatial;
  const sliders = scene.controls.map(([title, name, initial, min, max, step, format]) =>
    slider(root, title, name, initial, min, max, step, draw, format));
  function draw() {
    model = scene.model(...sliders.map(s => s.value));
    model.draw(profile);
    read(model.text);
    spatial?.update();
  }
  if (scene === scenes.slope) {
    const angle = root.querySelector("input");
    angle.parentNode.firstChild.style.minWidth = "6.5em";
    button(root, "Brattest opp", () => {
      angle.step = 0.01;
      sliders[0].value = 233.13;
    });
    angle.onpointerdown = () => { angle.step = 1; };
    angle.onkeydown = e => {
      if (["Home", "End", "PageUp", "PageDown"].includes(e.key) || e.key.startsWith("Arrow")) angle.step = 1;
    };
  }
  const controls = document.createElement("div");
  controls.innerHTML = '<div class="adjust"></div>';
  root.querySelector(".adjust").after(controls);
  button(controls, "Drei til venstre", () => spatial?.rotate(-PI/8));
  button(controls, "Drei til høyre", () => spatial?.rotate(PI/8));
  button(controls, "Start på nytt", () => {
    sliders.forEach((s,i) => { s.value = scene.controls[i][2]; });
    spatial?.rotate();
  });
  draw();

  const { domain, height, azimuth } = scene;
  spatial = attachBoard(frame, {
    box3D: [domain, domain, height], boxAspect: [1, 1, 0.85], azimuth
  }, (view, gl) => addGraph(view, gl, scene, () => model));
}

document.querySelectorAll("[data-felles3d]").forEach(mount);
document.querySelectorAll("[data-probe]").forEach(root => mountProbe(root, attachBoard));
