import { chart, panel, slider, button, samples, axes, fmt, teal, rust, ink } from "./charts.js";

export function clocks(a,t) {
  return a <= t && t < 4 ? [t,t-a] : [0,0];
}

function clock(root) {
  const report = panel(root,"To klokker i samme tidsvindu");
  const charts = [
    chart(root,"Klokken går allerede","Den første grafen følger tiden i målevinduet og er null ellers."),
    chart(root,"Klokken starter ved a","Den andre grafen viser tid siden start i målevinduet og er null ellers.")
  ];
  const start = slider(root,"Starttid a i sekunder","a",1,0,3.5,0.5,draw);
  const time = slider(root,"Avlesningstid t i sekunder","t",1,0,5,0.1,draw);
  button(root,"Ved start",()=>{time.value=start.value;});
  button(root,"Rett før slutt",()=>{time.value=3.9;});
  button(root,"Ved slutt",()=>{time.value=4;});
  const xy = (t,w) => [44+t*58,222-w*46];
  function draw() {
    const a = start.value, t = time.value;
    const values = clocks(a,t);
    charts.forEach((c,j) => {
      const offset = j*a;
      axes(c,xy,[0,1,2,3,4,5],[0,1,2,3,4],"Tid (s)","Registrert verdi (s)");
      c.line([xy(0,0),xy(a,0)],teal,3);
      c.line([xy(a,a-offset),xy(4,4-offset)],teal,3);
      c.line([xy(4,0),xy(5,0)],teal,3);
      for (const [x,y,open] of [[a,0,true],[a,a-offset,false],[4,4-offset,true],[4,0,false]]) {
        c.dot(xy(x,y),open?"white":teal,4.5,teal);
      }
      c.line([xy(t,0),xy(t,4.2)],rust,1.5,[5,4]);
      c.dot(xy(t,values[j]));
    });
    report("Ved t = "+fmt(t)+" s registrerer vi "+fmt(values[0])+" s fra den første klokken og "+
      fmt(values[1])+" s fra den andre. "+(t<a?"Målingen har ikke startet.":
      t<4?"Målingen er i gang.":"Målingen er avsluttet."));
  }
  draw();
}

export function circuit(t) {
  return [5-5*Math.exp(-t)*(Math.sin(t)+Math.cos(t)), 10*Math.exp(-t)*Math.sin(t)];
}

function capacitor(root) {
  const report = panel(root,"Strøm og spenning i kondensatoren");
  const voltage = chart(root,"Spenning over tid",
    "Spenningen starter på null, stiger litt forbi fem volt og nærmer seg deretter fem volt.");
  const phase = chart(root,"Strøm og spenning",
    "Strømmen når toppen mens spenningen fortsatt stiger. Kurven går i spiral mot fem volt og null ampere.");
  const {PI} = Math;
  const step = PI/80;
  const time = slider(root,"Tid t i sekunder","t",20,0,160,1,draw,j=>fmt(j*step)+" s");
  for (const [label,k] of [["0",0],["π/4",20],["π",80]]) {
    button(root,"t = "+label,()=>{time.value=k;});
  }
  const tv = (t,v) => [44+45*t,222-32*v];
  const vi = (v,i) => [44+48*v,193-41*i];
  function draw() {
    const j = time.value, t = step*j;
    const [v,i] = circuit(t);
    axes(voltage,tv,[0,1,2,3,4,5,6],[0,1,2,3,4,5,6],"Tid (s)","Spenning (V)");
    axes(phase,vi,[0,1,2,3,4,5,6],[-1,0,1,2,3,4],"Spenning (V)","Strøm (A)");
    voltage.line([tv(0,5),tv(2*PI,5)],ink,1.5,[6,4]);
    voltage.line(samples(t=>tv(t,circuit(t)[0]),0,2*PI,200),teal,3);
    phase.line(samples(t=>vi(...circuit(t)),0,2*PI,200),teal,3);
    voltage.line([tv(t,0),tv(t,v)],rust,2,[5,4]);
    voltage.dot(tv(t,v));
    phase.line([vi(v,0),vi(v,i),vi(0,i)],rust,2,[5,4]);
    phase.dot(vi(v,i));
    const trend = j===0 ? "Spenningen begynner å stige." : j===80 ? "Spenningen er på sitt høyeste."
      : j===160 ? "Spenningen har et lokalt minimum." : j<80 ? "Spenningen stiger." : "Spenningen synker.";
    report("Spenning "+fmt(v)+" V. Strøm "+fmt(i)+" A. "+trend);
  }
  draw();
}

if (typeof document !== "undefined") {
  document.querySelectorAll('[data-explore="clock"]').forEach(clock);
  document.querySelectorAll('[data-explore="circuit"]').forEach(capacitor);
}
