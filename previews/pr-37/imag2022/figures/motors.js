// One arrow per step, in the order the student actually ran the motors.
function mount(root) {
  const svg = root.querySelector("svg");
  const group = name => svg.querySelector("[data-" + name + "]");
  const [first, second] = root.querySelectorAll("[data-motor]");
  const undo = root.querySelector("[data-undo]");
  const reset = root.querySelector("[data-reset]");
  const steps = [];
  const unit = 32;
  const signed = n => String(n).replace("-", "−");

  function draw(tag, parent, attrs) {
    const el = document.createElementNS(svg.namespaceURI, tag);
    for (const [key, value] of Object.entries(attrs)) el.setAttribute(key, value);
    group(parent).append(el);
    return el;
  }
  for (let i = 1; i <= 8; i++) {
    draw("text", "ticks", { x: i*unit, y: 18, stroke: "#f4f8fa", "stroke-width": 3, "paint-order": "stroke" }).textContent = i;
  }
  for (let i = -4; i <= 4; i++) {
    draw("text", "ticks", { x: -17, y: 5-i*unit }).textContent = signed(i);
  }

  function update() {
    group("steps").replaceChildren();
    let a = 0, b = 0;
    for (const dir of steps) {
      // SVG's vertical axis points down, so a step forward has negative dy.
      draw("path", "steps", {
        transform: `translate(${unit*(a+b)} ${-unit*(a-b)}) scale(1 ${-dir})`,
        d: "M0 0L32 32M10 20H20V10",
        stroke: dir === 1 ? "#1862b1" : "#00765e"
      });
      if (dir === 1) a++;
      else b++;
    }
    const x = (a+b)*unit, y = -(a-b)*unit;
    group("position").setAttribute("cx", x);
    group("position").setAttribute("cy", y);
    group("guide").setAttribute("d", `M0 ${y}H${x}V0`);
    const position = `${a+b} mm til høyre og ${Math.abs(a-b)} mm ${a < b ? "bakover" : "fram"}`;
    svg.setAttribute("aria-label", "Målespissen er " + position + " fra start.");
    root.querySelector("output").textContent = [
      `Motor 1, a = ${a}   ·   Motor 2, b = ${b}`,
      `Mot høyre    a + b = ${a} + ${b} = ${a+b} mm`,
      `Framover    a − b = ${a} − ${b} = ${signed(a-b)} mm` + (a < b ? ` (${b-a} mm bakover)` : "")
    ].join("\n");
    first.disabled = a === 4;
    second.disabled = b === 4;
    undo.disabled = reset.disabled = !steps.length;
  }

  first.onclick = () => { steps.push(1); update(); };
  second.onclick = () => { steps.push(-1); update(); };
  undo.onclick = () => { steps.pop(); update(); };
  reset.onclick = () => { steps.length = 0; update(); };
  update();
}

document.querySelectorAll("[data-motors]").forEach(mount);
