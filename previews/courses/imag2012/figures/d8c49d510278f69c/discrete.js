// Alle figurene deler kursets knapper, fokusmarkering og tekstfelt.
const ink = "#19394b", teal = "#006560", pale = "#d4efeb", rust = "#a33310";
const circle = (x, y, r, fill, stroke = ink) =>
  `<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}" stroke="${stroke}" stroke-width="2"/>`;
const text = (x, y, value, color = ink) =>
  `<text x="${x}" y="${y}" fill="${color}" text-anchor="middle" dominant-baseline="central">${value}</text>`;
const line = ([x, y], [u, v], color, width) =>
  `<line x1="${x}" y1="${y}" x2="${u}" y2="${v}" stroke="${color}" stroke-width="${width}"/>`;
function ring(n, r) {
  return Array.from({length: n}, (_, i) => {
    const a = 2 * Math.PI * i / n;
    return [160 + r * Math.sin(a), 148 - r * Math.cos(a)];
  });
}

function panel(root, height) {
  root.innerHTML = `<div class="adjust"></div>
    <svg viewBox="0 0 320 ${height}" aria-hidden="true"
      style="display:block;width:100%;max-width:26rem;margin:auto;background:#f3f8f8;font:bold 16px system-ui;border-radius:.5rem"></svg>
    <div class="readout" role="status" aria-atomic="true"></div>`;
  const controls = root.querySelector(".adjust");
  function button(title, action) {
    const b = document.createElement("button");
    b.type = "button";
    b.textContent = title;
    b.addEventListener("click", action);
    controls.append(b);
    return b;
  }
  function show(svg, message) {
    root.querySelector("svg").innerHTML = svg;
    root.querySelector(".readout").textContent = message;
  }
  return {button, show};
}

function sets(root) {
  const {button, show} = panel(root, 201);
  const regions = [[1, 2], [3, 4], [5, 6], [7, 8]];
  const choices = {"Union": [0, 1, 2], "Snitt": [1], "A uten B": [0],
    "Utenfor A": [2, 3], "Nøyaktig én": [0, 2]};
  function draw(title) {
    const selected = choices[title];
    buttons.forEach(b => b.setAttribute("aria-pressed", b.textContent === title));
    let svg = circle(115, 93, 76, "none") + circle(205, 93, 76, "none")
      + text(93, 40, "A") + text(227, 40, "B") + text(18, 18, "U");
    regions.forEach((items, i) => items.forEach((value, j) => {
      const x = [83, 160, 237, 299][i], y = 75 + 38*j;
      const hit = selected.includes(i);
      if (hit) svg += circle(x, y, 16, teal, teal);
      svg += text(x, y, value, hit ? "white" : ink);
    }));
    show(svg, `${title} · ${selected.flatMap(i => regions[i]).join(", ")}`);
  }
  const buttons = Object.keys(choices).map(t => button(t, () => draw(t)));
  draw("Snitt");
}

function bits(root) {
  const {button, show} = panel(root, 94);
  const codes = ["100", "101", "110", "111", "010", "010", "001", "000"];
  const values = [1, 0, 1];
  const buttons = values.map((_, i) => button("", () => {
    values[i] ^= 1;
    draw();
  }));
  function draw() {
    buttons.forEach((b, i) => {
      b.textContent = `${"ABC"[i]} = ${values[i]}`;
      b.setAttribute("aria-pressed", Boolean(values[i]));
    });
    const code = values.join("");
    const matches = [];
    const svg = codes.map((c, i) => {
      const x = 27 + 38*i;
      if (c === code) matches.push(i+1);
      return circle(x, 29, 16, c === code ? teal : "white")
        + text(x, 29, i+1, c === code ? "white" : ink) + text(x, 65, c);
    }).join("");
    const allowed = (values[0] || values[1]) && !values[2];
    show(svg, `Kode ${code} · ${allowed ? "Tillatt" : "Avvist"}. Treff blant platene: ${matches.join(", ") || "ingen"}.`);
  }
  draw();
}

function logic(root) {
  const {button, show} = panel(root, 298);
  let row = 0;
  const bits = ["p", "q", "s"].map((name, i) => button(name, () => {
    row ^= 4 >> i;
    draw();
  }));
  function draw() {
    const headers = ["p", "q", "s", "K", "F"];
    const names = ["Ada", "Bo", "Sperre"];
    const x = [32, 78, 124, 211, 265];
    let svg = headers.map((h, i) => text(x[i], 21, h)).join("");
    let message;
    for (let j = 0; j < 8; j++) {
      const p = j >> 2, q = (j >> 1) & 1, s = j & 1;
      const k = Number((p || q) && !s), f = Number(p || (q && !s));
      const values = [p, q, s, k, f], y = 54 + j*31;
      if (row === j) {
        svg += `<rect x="6" y="${y-15}" width="308" height="30" rx="6" fill="${pale}"/>` + text(12, y, "›");
        bits.forEach((b, i) => {
          b.textContent = `${names[i]} (${headers[i]}) = ${values[i]}`;
          b.setAttribute("aria-pressed", Boolean(values[i]));
        });
        const approval = p ? (q ? "Begge har godkjent" : "Bare Ada har godkjent")
                           : (q ? "Bare Bo har godkjent" : "Ingen har godkjent");
        message = `Rad ${p}${q}${s} · ${approval}. Sperren er ${s ? "på" : "av"}. ` +
          `Krav ${k}, system ${f}. ${k === f ? "Samsvar." : "Avvik!"}`;
      }
      svg += values.map((v, i) => text(x[i], y, v)).join("");
      if (k !== f) svg += text(298, y, "≠", rust);
    }
    show(svg, message);
  }
  draw();
}

function proof(root) {
  const {button, show} = panel(root, 210);
  const cells = [[1, 0], [1, 1], [0, 1]];
  const buttons = cells.map((row, i) => row.map((_, j) => button("", () => {
    row[j] ^= 1;
    draw();
  })));
  function draw() {
    const rows = cells.map(r => r.some(Boolean));
    const cols = [0, 1].map(j => cells.every(r => r[j]));
    let svg = text(102, 24, "X") + text(182, 24, "Y") + text(261, 24, "Minst én");
    cells.forEach((row, i) => {
      const y = 60 + i * 40;
      svg += text(34, y, "ABC"[i]) + text(261, y, rows[i] ? "Ja" : "Nei");
      row.forEach((v, j) => {
        const b = buttons[i][j];
        b.textContent = `${"ABC"[i]} · ${"XY"[j]} = ${v}`;
        b.setAttribute("aria-pressed", Boolean(v));
        svg += circle(102 + 80*j, y, 16, v ? teal : "white")
          + text(102 + 80*j, y, v, v ? "white" : ink);
      });
    });
    svg += text(34, 184, "Alle") + cols.map((v, j) => text(102 + 80*j, 184, v ? "Ja" : "Nei")).join("");
    show(svg, `Leser for hver fil? ${rows.every(Boolean) ? "Ja" : "Nei"}. Én leser for alle? ${cols.some(Boolean) ? "Ja" : "Nei"}.`);
  }
  draw();
}

function periods(root) {
  const {show} = panel(root, 296);
  const points = ring(15, 123);
  const controls = root.querySelector(".adjust");
  controls.innerHTML = '<label>Steglengde <input type="range" min="1" max="15" value="6"></label>';
  const input = controls.querySelector("input");
  function draw() {
    const step = Number(input.value);
    const path = [1];
    let svg = circle(160, 148, 123, "none", "#94afba");
    do {
      const last = path.at(-1), next = (last + step) % 15;
      svg += line(points[last], points[next], teal, 3);
      path.push(next);
    } while (path.at(-1) !== 1);
    points.forEach(([x, y], i) => {
      const fill = i === 1 ? rust : path.includes(i) ? teal : "white";
      svg += circle(x, y, 17, fill) + text(x, y, i, fill === "white" ? ink : "white");
    });
    show(svg, `Steg ${step} · Periode ${path.length - 1}. ${path.join(" → ")}`);
  }
  input.addEventListener("input", draw);
  draw();
}

function graphs(root) {
  const {button, show} = panel(root, 296);
  const points = ring(6, 109);
  const names = "ABCDEF";
  let depth = false, closed = false, count = 1;
  const method = button("BFS", () => {depth = !depth; count = 1; draw();});
  const gate = button("Steng F", () => {closed = !closed; count = 1; draw();});
  const back = button("Forrige", () => {count--; draw();});
  const next = button("Neste", () => {count++; draw();});
  function draw() {
    method.textContent = depth ? "DFS" : "BFS";
    method.setAttribute("aria-label", `Viser ${method.textContent}. Bytt til ${depth ? "BFS" : "DFS"}`);
    gate.textContent = closed ? "Åpne F" : "Steng F";
    const neighbors = {A: "BF", B: "AC", C: "BD", D: "CE", E: "DF", F: "AE"};
    const order = ["A"], parents = [];
    function expand(node) {
      for (const v of neighbors[node]) {
        if ((closed && v === "F") || order.includes(v)) continue;
        order.push(v);
        parents.push(node);
        if (depth) expand(v);
      }
    }
    if (depth) expand("A");
    else for (const node of order) expand(node);
    const seen = order.slice(0, count);
    back.disabled = count === 1;
    next.disabled = count === order.length;
    let svg = "", tree = [];
    for (let i = 0; i < (closed ? 4 : 6); i++) {
      svg += line(points[i], points[(i+1)%6], "#93aab5", 2);
    }
    for (let j = 1; j < count; j++) {
      const a = parents[j-1], b = order[j];
      tree.push(a + "–" + b);
      svg += line(points[names.indexOf(a)], points[names.indexOf(b)], teal, 7);
    }
    points.forEach(([x, y], i) => {
      if (closed && i === 5) return;
      const rank = seen.indexOf(names[i]);
      svg += circle(x, y, 25, rank < 0 ? "white" : teal)
        + text(x, y, names[i] + (rank < 0 ? "" : " " + (rank+1)), rank < 0 ? ink : "white");
    });
    show(svg, `${method.textContent} · ${closed ? "F stengt" : "F åpen"}. Oppdaget ${[...seen].join(", ")}. Kanter i søketreet: ${tree.join(", ") || "ingen ennå"}.`);
  }
  draw();
}

const scenes = {sets, bits, logic, proof, periods, graphs};
document.querySelectorAll("[data-discrete]").forEach(root => scenes[root.dataset.discrete](root));
