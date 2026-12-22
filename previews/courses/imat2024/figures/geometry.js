import { chart, panel, slider, button, samples, axes, fmt, ink, rust, teal } from "./charts.js";

const {sin, cos, sqrt, PI, abs, hypot} = Math;
const degrees = PI / 180;
// The lesson text and the Python cells call the tangent-plane mesh orange.
const orange = "#cc6600";
const scenes = {
  level: {
    title: "Skål og vannkant", view: "Skål", graph: "Vannkant sett ovenfra",
    alt: "Høyden er x² + y². Alle punktene på vannkanten har samme høyde.",
    description: "Sirkelen har sentrum i origo. Ved høyde null står bare sentrum igjen.",
    range: ["Vannhøyde c", "c", 1, 0, 2, 0.1], scale: 1.5, low: 0, high: 4.5,
    f: (x,y) => x*x + y*y
  },
  slope: {
    title: "Snitt gjennom sinusflaten", view: "Flate rundt (2, −1)", graph: "Snitt og tangent",
    alt: "Linjen i grunnplanet går gjennom (2, −1). Kurven viser høyden over linjen.",
    description: "Kurven går gjennom samme punkt ved t lik null. Den stiplede linjen viser tangenten.",
    range: ["Retningsvinkel i grader", "Vinkel", -45, -180, 180, 1],
    center: [2,-1], scale: 1, low: -1, high: 1, f: (x,y) => sin(x*y)
  },
  saddle: {
    title: "Snitt gjennom et sadelpunkt", view: "Sadel", graph: "Høyde langs linjen",
    alt: "Flaten x² − y² stiger langs x-aksen og faller langs y-aksen fra origo.",
    description: "Snitt gjennom origo. Vinkelen bestemmer om kurven vender opp eller ned eller er vannrett.",
    range: ["Retningsvinkel i grader", "Vinkel", 0, 0, 180, 5],
    scale: 1, low: -1, high: 1, f: (x,y) => x*x - y*y
  },
  plane: {
    title: "Tangentplanet langs diagonalen", view: "Halvkule", graph: "Snitt langs x = y",
    alt: "Et rutenett viser tangentplanet i punktet over (a, a) i første kvadrant.",
    description: "Den stiplede tangenten ligger over kurven unntatt i berøringspunktet.",
    range: ["Koordinaten a", "a", 0, 0, 2, 0.1], scale: 3, low: 0, high: 3,
    f: (x,y) => sqrt(Math.max(0, 9-x*x-y*y))
  },
  road: {
    title: "Avstand med bibetingelsen x + y = 2", view: "Kvadrert avstand", graph: "Kart over veien",
    alt: "Høyden er avstanden til hytta i andre. Den markerte kurven følger veien.",
    description: "Veien er linjen x + y = 2. Sirkelen har sentrum ved hytta og går gjennom valgt punkt.",
    range: ["Punktets x-koordinat på veien", "x", 0, 0, 2, 0.05], scale: 2, low: 0, high: 8,
    f: (x,y) => x*x + y*y
  }
};

// Use the same coordinates for the spatial curve, its profile and the text.
export function section(kind, value) {
  const f = scenes[kind].f;
  if (kind === "level") {
    const r = sqrt(value);
    return {
      path: samples(t => [r*cos(t), r*sin(t), value], 0, 2*PI), mark: [r,0,value],
      text: r ? "Høyde " + fmt(value) + ". Vannkanten er en sirkel med radius " + fmt(r) + "."
        : "Ved høyde 0 er nivåmengden ett punkt, bunnen i (0, 0)."
    };
  }
  if (kind === "road") {
    const at = x => [x, 2-x, f(x,2-x)];
    const mark = at(value);
    return {
      path: samples(at, 0, 2), mark,
      text: "Punkt (" + fmt(value) + "; " + fmt(2-value) + "). Avstand " + fmt(sqrt(mark[2])) +
        " km. Kvadrert avstand " + fmt(mark[2]) + " km². Sirkelen " +
        (value === 1 ? "tangerer veien." : "treffer veien to steder.")
    };
  }
  if (kind === "plane") {
    const a = value, z = f(a,a), slope = -2*a/z;
    return {
      path: samples(t => [t,t,f(t,t)], 0, 3/sqrt(2)), mark: [a,a,z], slope,
      tangent: (x,y) => z - a*(x+y-2*a)/z,
      text: "Ved (" + fmt(a) + "; " + fmt(a) + ") er høyden " + fmt(z) +
        ". Hver av de to partiellderiverte er " + fmt(-a/z) +
        ". Stigningstallet langs (t, t) er " + fmt(slope) + "."
    };
  }
  const [x,y] = scenes[kind].center ?? [0,0];
  const u = cos(value*degrees), v = sin(value*degrees);
  const at = t => [x+t*u, y+t*v, f(x+t*u,y+t*v)];
  const slope = cos(x*y)*(y*u+x*v);
  const coeff = cos(2*value*degrees);
  const info = abs(coeff) < 1e-10 ? "Snittet er vannrett. Høyden er null overalt."
    : "Snittet har " + (coeff > 0 ? "bunnpunkt" : "toppunkt") +
      " ved t = 0. Høyden ved t = 1 er " + fmt(coeff) + ".";
  return {
    path: samples(at, -1, 1), mark: at(0), slope,
    text: "Retning (" + fmt(u) + "; " + fmt(v) + "). " +
      (kind === "saddle" ? info : "Stigningstall i (2, −1) " + fmt(slope) + ".")
  };
}

function profile(c, kind, value, s) {
  if (kind === "level" || kind === "road") {
    const road = kind === "road";
    const xy = (x,y) => [180+50*x, 133-50*y];
    const ticks = [-2,-1,0,1,2];
    axes(c, xy, ticks, ticks, road ? "x (km)" : "x", road ? "y (km)" : "y");
    const r = sqrt(s.mark[2]);
    c.line(samples(t => xy(r*cos(t), r*sin(t)),0,2*PI), road ? teal : rust, 3);
    if (road) c.line([xy(-0.3,2.3),xy(2.3,-0.3)],rust,3);
    const pt = xy(...s.mark);
    c.line([xy(0,0), pt], ink, 2, [6,4]);
    c.dot(xy(0,0),ink,4);
    c.dot(pt);
    return;
  }
  if (kind === "plane") {
    const tz = (t,z) => [52+128*t, 225-59*z];
    axes(c, tz, [0,0.5,1,1.5,2], [0,1,2,3], "t", "Høyde");
    c.line(s.path.map(([t,,z]) => tz(t,z)), teal, 3);
    const start = Math.max(0,value-0.55), end = Math.min(3/sqrt(2),value+0.55);
    c.line([start,end].map(t=>tz(t,s.tangent(t,t))), rust, 2.5, [6,4]);
    c.dot(tz(value,s.mark[2]));
    return;
  }
  const tz = (t,z) => [186+130*t, 135-92*z];
  axes(c,tz,[-1,-0.5,0,0.5,1],[-1,-0.5,0,0.5,1],"t","Høyde");
  c.line(s.path.map((p,i) => tz(2*i/(s.path.length-1)-1, p[2])), kind === "saddle" ? rust : teal, 3);
  if (kind === "slope") {
    const z = s.mark[2];
    c.ctx.save();
    c.ctx.beginPath();
    c.ctx.rect(56,43,260,184);
    c.ctx.clip();
    c.line([-1,1].map(t => tz(t,z+s.slope*t)), rust, 2.5, [6,4]);
    c.ctx.restore();
  }
  c.dot(tz(0,s.mark[2]));
}

// A small orthographic surface mesh. Sort patches back to front in the
// horizontal plane and keep the selected trace visible through the surface.
function surface(c, kind, view) {
  const {scale, center = [0,0], low, high, f} = scenes[kind];
  const [cx,cy] = center;
  const angle = view*degrees, ux = cos(angle), uy = sin(angle);
  function project(x,y,z) {
    const u = (x-cx)/scale, v = (y-cy)/scale;
    return [180+104*(ux*u-uy*v), 194-49*(uy*u+ux*v)-99*(z-low)/(high-low)];
  }
  // Follow the ray towards the eye. Each step keeps both coordinates in
  // project() fixed. A change of side means the ray crossed the surface
  // before reaching the viewer. Skip the starting point on the surface.
  function hidden([x,y,z]) {
    const step = scale/36; // half a mesh interval
    let previous;
    for (let i = 1; i <= 128; i++) {
      const a = x - i*step*uy, b = y - i*step*ux;
      if (kind === "plane") {
        if (a*a + b*b > 9) continue;
      } else if (abs(a-cx) > scale || abs(b-cy) > scale) break;
      const delta = f(a,b) - z - i*step*49*(high-low)/(99*scale);
      if (previous !== undefined && previous*delta <= 0) return true;
      previous = delta;
    }
    return false;
  }

  function trace(path, color, width, halo = false) {
    let obscured = hidden(path[0]), points = [project(...path[0])];
    function stroke() {
      const dash = obscured ? [4,4] : [];
      if (halo) c.line(points, "white", obscured ? 3.5 : 5, dash);
      c.line(points, color, obscured ? width*0.7 : width, dash);
    }
    for (const p of path.slice(1)) {
      const next = hidden(p);
      points.push(project(...p));
      if (next !== obscured) {
        stroke();
        points = [points.at(-1)];
        obscured = next;
      }
    }
    if (points.length > 1) stroke();
  }

  function vertex(i,j) {
    let x = cx + scale*(i/18-1), y = cy + scale*(j/18-1);
    if (kind === "plane") {
      const r = 3*sin(i*PI/72);
      x = r*cos(j*PI/18);
      y = r*sin(j*PI/18);
    }
    const z = f(x,y);
    return { pos: project(x,y,z), depth: uy*x+ux*y, band: (z-low)/(high-low) };
  }
  const rows = Array.from({length:37}, (_,i) => Array.from({length:37}, (_,j) => vertex(i,j)));
  const tiles = [];
  for (let i=0;i<36;i++) {
    for (let j=0;j<36;j++) {
      const a = rows[i][j], b = rows[i+1][j], d = rows[i][j+1], e = rows[i+1][j+1];
      const mid = (a.band+b.band+d.band+e.band)/4;
      const light = 72-19*mid+Math.max(-10,Math.min(10,100*(b.band-d.band)));
      tiles.push({ points:[a.pos,b.pos,e.pos,d.pos,a.pos], depth:a.depth+b.depth+d.depth+e.depth,
                   color:"hsl("+(196-41*mid)+" 43% "+light+"%)", i,j });
    }
  }
  c.clear();
  for (const n of [-1,-0.5,0,0.5,1]) {
    c.line([-1,1].map(t=>project(cx+t*scale,cy+n*scale,low)));
    c.line([-1,1].map(t=>project(cx+n*scale,cy+t*scale,low)));
  }
  for (const {points,color,i,j} of tiles.sort((a,b)=>b.depth-a.depth)) {
    c.line(points,color,1.1);
    c.ctx.fillStyle = color;
    c.ctx.fill();
    // Draw both sides of a grid line as either patch can face the viewer.
    const mesh = "#174e61b3";
    if (i%3 === 0) c.line(points.slice(3),mesh,0.8);
    if (i%3 === 2) c.line(points.slice(1,3),mesh,0.8);
    if (j%3 === 0) c.line(points.slice(0,2),mesh,0.8);
    if (j%3 === 2) c.line(points.slice(2,4),mesh,0.8);
  }
  // Orientation key outside the surface, so labels never cover a trace.
  for (const [dx,dy,name] of [[ux,-uy,"x"],[-uy,-ux,"y"]]) {
    const end = [45+23*dx, 251+14*dy];
    c.line([[45,251],end],ink,1.7);
    c.dot(end,ink,3);
    c.text([45+35*dx,256+22*dy],name);
  }
  return s => {
    if (s.tangent) {
      const [a] = s.mark;
      const step = .25/sqrt(1+s.slope*s.slope/4);
      for (let k=-4;k<=4;k++) {
        const x = a+k*step;
        for (const swap of [true,false]) {
          trace(samples(y => [swap?x:y,swap?y:x,s.tangent(x,y)],
            a-4*step, a+4*step, 48), orange, 1.4);
        }
      }
    }
    trace(s.path, rust, 2.8, true);
    const mark = project(...s.mark);
    if (hidden(s.mark)) c.dot(mark, "white", 5, rust);
    else c.dot(mark);
  };
}

function setup(root) {
  const kind = root.dataset.explore, def = scenes[kind];
  const report = panel(root,def.title);
  const left = chart(root,def.view,def.alt + " Skjulte deler er stiplet. Et skjult punkt vises med åpen ring.");
  const right = chart(root,def.graph,def.description);
  const angle = def.range[0].startsWith("Retning");
  const control = slider(root,...def.range,draw,angle ? n=>n+"°" : fmt);
  let view = kind === "plane" ? -95 : 30;
  // Reuse the background when only the selected curve changes.
  let layer, trace;
  function draw() {
    if (!layer) {
      trace = surface(left,kind,view);
      layer = document.createElement("canvas");
      layer.width = left.canvas.width;
      layer.height = left.canvas.height;
      layer.getContext("2d").drawImage(left.canvas,0,0);
    } else {
      left.clear();
      left.ctx.drawImage(layer,0,0,360,282);
    }
    const s = section(kind,control.value);
    trace(s);
    profile(right,kind,control.value,s);
    report(s.text);
  }
  function rotate(next) {
    view = next;
    layer = null;
    draw();
  }
  button(root,"Drei mot venstre",()=>rotate(view-20));
  button(root,"Drei mot høyre",()=>rotate(view+20));
  button(root,"Til start",()=>{
    view = kind === "plane" ? -95 : 30;
    layer = null;
    control.value = def.range[2];
  });
  const canvas = left.canvas;
  let start, origin;
  canvas.className = "spin";
  canvas.onpointerdown = e => {
    if (e.button !== 0) return;
    start = e.clientX;
    origin = view;
    canvas.setPointerCapture(e.pointerId);
  };
  canvas.onpointermove = e => {
    if (canvas.hasPointerCapture(e.pointerId)) rotate(origin+(e.clientX-start)*0.6);
  };
  draw();
}

if (typeof document !== "undefined") {
  for (const root of document.querySelectorAll(".lesson-figure[data-explore]")) {
    if (Object.hasOwn(scenes,root.dataset.explore)) setup(root);
  }
}
