import { fmt, samples } from "../charts.js";

const { cos, sin, PI } = Math;
const radius = 3;
const raised = 10.7;
const blue = "#1862b1", green = "#00765e", orange = "#c74c00", ink = "#19394b";
const height = (x, y) => x*x + y*y;

function drawBowl(view, tip) {
  // Polar parameters give the bowl a circular rim exactly at r = 3, z = 9.
  const bowl = view.create("glsurface3d", [
    (r,t) => r*cos(t), (r,t) => r*sin(t), r => r*r, [0,radius], [0,2*PI]
  ], {
    resolution: [48, 96], seam: { v: "periodic" },
    colorMap: (_x,_y,z) => [65 + 9*z, 144 + 7*z, 172 + 6*z],
    fillOpacity: 0.48, occluder: true, wire: { visible: false },
    wireframe: { lines: 8, strokeColor: "#7aa7b7" }
  });

  // The bowl stays translucent. Only the portions behind the wall are dashed.
  const hidden = { dash: [5,4], opacity: 0.75, width: 0.8 };
  const line = (path, strokeColor, strokeWidth, options) => view.create("polyline3d", [path], {
    strokeColor, strokeWidth, occlusion: hidden, ...options
  });
  const circle = (r, z) => samples(t => [r*cos(t), r*sin(t), z], 0, 2*PI);
  line(circle(radius, 9), "#38697a", 2, { occlusion: false });
  // A vertical section through the selected spot makes the contact visible
  // through the near wall. At the bottom every section has the same profile.
  line(() => {
    const angle = Math.atan2(tip.y, tip.x);
    return samples(r => [r*cos(angle), r*sin(angle), r*r], -radius, radius);
  }, "#326f85", 1.8, {
    occlusion: {
      ...hidden, on: bowl,
      // Parameters of the polar mesh, including the opposite half of the section.
      uv: ({p: [x,y]}) => [Math.hypot(x,y), (Math.atan2(y,x) + 2*PI) % (2*PI)]
    }
  });

  // The two moves lie in a horizontal reference plane through the bottom.
  const origin = [0,0,0];
  line(circle(radius, 0), "#809da9", 1, { dash: [4,4], occlusion: false });
  line(() => [origin, [tip.x,0,0]], blue, 4, { halo: true });
  line(() => [[tip.x,0,0], [tip.x,tip.y,0]], green, 4, { halo: true });
  const position = () => [tip.x,tip.y,tip.z];
  const vertical = () => [[tip.x,tip.y,0], position()];
  line(() => tip.contact ? [] : vertical(), "#486679", 1.6, { dash: [4,4], occlusion: false });
  line(() => tip.contact ? vertical() : [], orange, 4, { halo: true });
  line(() => [position(), [tip.x,tip.y,12.4]], ink, 4, { halo: true });
  line(() => [[tip.x,tip.y,11.6], [tip.x,tip.y,12.4]], ink, 9);
  for (const [location, color, size] of [
    [() => origin.slice(), ink, 2.5], [position, "#bf203c", 5]
  ]) {
    view.create("point3d", [location], {
      name: "", withLabel: false, fixed: true, fillColor: color, strokeColor: "white", strokeWidth: 2, gradient: "none", size
    });
  }

  // Keep the labels outside the silhouette as the bowl turns.
  function label(point, side, text) {
    const projected = () => view.project3DTo2D(point());
    const y = () => projected()[2];
    view.create("segment", [[() => projected()[1], y], [1.4*side, y]], {
      fixed: true, strokeColor: "#496d7c", strokeWidth: 1, dash: 2
    });
    view.create("text", [1.48*side, y, text], {
      display: "internal", anchorX: side < 0 ? "right" : "left", fixed: true,
      strokeColor: ink, fontSize: () => Math.min(15, view.board.canvasWidth / 18)
    });
  }
  label(() => origin, -1, "Bunn");
  label(position, 1, "Spiss");
}

export function mountProbe(root, attachBoard) {
  const [side, forward] = root.querySelectorAll("input");
  const map = root.querySelector("svg");
  const dot = map.querySelector("[data-tip]");
  const measure = root.querySelector("[data-measure]");
  const output = root.querySelector("output");
  const tip = {};
  let spatial, animation;
  move();
  spatial = attachBoard(root.querySelector("iframe"), {
    box3D: [[-3,3], [-3,3], [-0.5,12.5]], azimuth: 0.3, elevation: 0.63, extent: 2.66
  }, view => drawBowl(view, tip));

  function label(input, value, negative, positive, neutral) {
    const text = fmt(Math.abs(value)) + " cm " + (value < 0 ? negative : value > 0 ? positive : neutral);
    input.previousElementSibling.textContent = text;
    input.setAttribute("aria-valuetext", text);
  }

  // Lift before any horizontal move, including a move during the descent.
  function move() {
    cancelAnimationFrame(animation);
    measure.removeAttribute("aria-disabled");
    const x = side.valueAsNumber, y = forward.valueAsNumber;
    Object.assign(tip, { x, y, z: raised, contact: false });
    label(side, x, "til venstre", "til høyre", "sideveis");
    label(forward, y, "bakover", "fram", "fram");
    const u = 36*x, v = -36*y;
    map.querySelector("[data-side]").setAttribute("x2", u);
    const leg = map.querySelector("[data-forward]");
    leg.setAttribute("x1", u);
    leg.setAttribute("x2", u);
    leg.setAttribute("y2", v);
    dot.setAttribute("cx", u);
    dot.setAttribute("cy", v);
    measure.disabled = height(x,y) > radius*radius;
    measure.textContent = "Senk spissen";
    output.textContent = measure.disabled ? "Utenfor skålen. Flytt spissen nærmere midten." : "Høyde over bunnen: ?";
    spatial?.update();
  }

  measure.onclick = () => {
    if (measure.hasAttribute("aria-disabled")) return;
    if (tip.contact) return move();
    const z = height(tip.x,tip.y);
    const start = performance.now();
    const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
    // Keep keyboard focus on the button while its action is in progress.
    measure.setAttribute("aria-disabled", "true");
    output.textContent = "Spissen senkes …";
    function descend(now) {
      const t = reduced ? 1 : Math.max(0, Math.min(1, (now-start)/850));
      tip.z = raised + (z-raised) * (t*t*(3-2*t));
      tip.contact = t === 1;
      spatial.update();
      if (tip.contact) {
        output.textContent = "Høyde over bunnen: " + fmt(z) + " cm";
        measure.textContent = "Løft spissen";
        measure.removeAttribute("aria-disabled");
      } else animation = requestAnimationFrame(descend);
    }
    animation = requestAnimationFrame(descend);
  };

  // The map uses 36 SVG units per centimetre, also when the page is resized.
  function select(event) {
    const p = new DOMPoint(event.clientX, event.clientY).matrixTransform(map.getScreenCTM().inverse());
    side.value = p.x / 36;
    forward.value = -p.y / 36;
    move();
  }
  map.onpointerdown = event => {
    if (event.isPrimary && event.button === 0) {
      map.setPointerCapture(event.pointerId);
      select(event);
    }
  };
  map.onpointermove = event => {
    if (map.hasPointerCapture(event.pointerId)) select(event);
  };
  side.oninput = forward.oninput = move;
  for (const button of root.querySelectorAll("[data-turn]")) {
    button.onclick = () => spatial.rotate(Number(button.dataset.turn)*PI/8);
  }
  root.querySelector("[data-reset]").onclick = () => {
    side.value = side.defaultValue;
    forward.value = forward.defaultValue;
    spatial.rotate();
    move();
  };
}
