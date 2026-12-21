// Local diagrams. Keep every coordinate in the same 360 × 282 logical space.
export const ink = "#19394b", teal = "#006560", rust = "#ae320d", grid = "#bbced2";
const number = new Intl.NumberFormat("nb-NO", { maximumFractionDigits: 4 });
export const fmt = x => number.format(Math.abs(x) < 0.00005 ? 0 : x);

export function chart(root, caption, description) {
  const box = document.createElement("div");
  const title = document.createElement("div");
  const canvas = document.createElement("canvas");
  title.textContent = caption;
  canvas.setAttribute("role", "img");
  canvas.setAttribute("aria-label", description);
  box.append(title, canvas);
  root.querySelector(".views").append(box);
  const ratio = Math.min(3, Math.max(2, window.devicePixelRatio || 1));
  canvas.width = Math.round(360 * ratio);
  canvas.height = Math.round(282 * ratio);
  const ctx = canvas.getContext("2d");
  ctx.scale(ratio, ratio);
  ctx.lineCap = "round";
  ctx.lineJoin = "round";
  ctx.font = "16px system-ui, sans-serif";
  return {
    canvas, ctx,
    clear() { ctx.clearRect(0, 0, 360, 282); },
    line(points, color = grid, width = 1, dash = []) {
      ctx.beginPath();
      for (const p of points) ctx.lineTo(...p);
      ctx.strokeStyle = color;
      ctx.lineWidth = width;
      ctx.setLineDash(dash);
      ctx.stroke();
      ctx.setLineDash([]);
    },
    text([x,y], value, align = "center", color = ink) {
      ctx.fillStyle = color;
      ctx.textAlign = align;
      ctx.fillText(value, x, y);
    },
    dot([x,y], color = rust, radius = 6, border = "white") {
      ctx.beginPath();
      ctx.arc(x, y, radius, 0, 2 * Math.PI);
      ctx.fillStyle = color;
      ctx.fill();
      ctx.lineWidth = 2;
      ctx.strokeStyle = border;
      ctx.stroke();
    }
  };
}

export function samples(fn, lo, hi, n = 100) {
  return Array.from({length: n + 1}, (_, i) => fn(lo + i * (hi - lo) / n));
}

export function axes(c, point, xs, ys, xlabel, ylabel) {
  c.clear();
  for (const y of ys) {
    c.line([point(xs[0], y), point(xs.at(-1), y)], y === 0 ? ink : grid);
    c.text([point(xs[0], y)[0] - 8, point(0, y)[1] + 5], fmt(y), "right");
  }
  for (const x of xs) {
    c.line([point(x, ys[0]), point(x, ys.at(-1))], x === 0 ? ink : grid);
    c.text([point(x, 0)[0], point(x, ys[0])[1] + 20], fmt(x));
  }
  c.text([point(xs[0], 0)[0], 20], ylabel, "left");
  c.text([340, 273], xlabel, "right");
}

export function panel(root, title) {
  root.setAttribute("role", "group");
  root.setAttribute("aria-label", title);
  root.innerHTML = '<div class="views"></div><div class="adjust"></div>' +
    '<div class="readout" role="status" aria-atomic="true"></div>';
  return text => { root.querySelector(".readout").textContent = text; };
}

export function slider(root, title, name, initial, min, max, step, draw, format = fmt) {
  const label = document.createElement("label");
  const text = document.createElement("span");
  const input = document.createElement("input");
  input.setAttribute("aria-label", title);
  Object.assign(input, {type: "range", min, max, step, value: initial});
  label.append(text, input);
  root.querySelector(".adjust").append(label);
  function sync() {
    const value = format(Number(input.value));
    text.textContent = name + " = " + value;
    input.setAttribute("aria-valuetext", value);
  }
  sync();
  input.oninput = () => { sync(); draw(); };
  return {
    get value() { return Number(input.value); },
    set value(n) { input.value = n; sync(); draw(); }
  };
}

export function button(root, label, action) {
  const control = document.createElement("button");
  control.type = "button";
  control.textContent = label;
  control.onclick = action;
  root.querySelector(".adjust").append(control);
}
