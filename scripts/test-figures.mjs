// No DOM, network or third-party packages. Check the data used by the actual diagrams.
import assert from "node:assert/strict";
import { section } from "../figures/geometry.js";
import { clocks, circuit } from "../figures/signals.js";

const {sin, cos, sqrt, abs, PI} = Math;
function near(x,y,eps=1e-10) {
  assert.ok(abs(x-y)<eps, x+" differs from "+y);
}

for (let j=0; j<=20; j++) {
  const h = j/10;
  for (const [x,y,z] of section("level",h).path) {
    near(x*x+y*y,h);
    near(z,h);
  }
  const {mark, tangent, slope} = section("plane",h);
  const [x,y,z] = mark;
  near(x*x+y*y+z*z,9);
  near(tangent(x,y),z);
  near(x*0.4+y*0.7+z*tangent(0.4,0.7),9);
  near(slope,-2*h/z);
}
near(section("plane",2).slope,-4);

for (let deg=-180; deg<=180; deg++) {
  const a = deg*PI/180;
  const {path,slope} = section("slope",deg);
  const f = t=>sin((2+t*cos(a))*(-1+t*sin(a)));
  near(slope,(f(1e-6)-f(-1e-6))/2e-6,1e-8);
  path.forEach(([x,y,z],i)=>near(z,f(i/50-1)));
  section("saddle",deg).path.forEach(([x,y,z],i)=>near(z,(i/50-1)**2*cos(2*a)));
}
near(section("slope",-45).slope,-3*cos(2)/sqrt(2));
assert.match(section("saddle",45).text,/vannrett/);
assert.match(section("saddle",90).text,/toppunkt/);
for (let j=0; j<=40; j++) {
  const {mark:[x,y,z]} = section("road",j/20);
  near(x+y,2);
  near(z,2*(x-1)**2+2);
}

for (let a=0; a<4; a+=0.5) {
  assert.deepEqual(clocks(a,a),[a,0]);
  assert.deepEqual(clocks(a,a-0.1),[0,0]);
  assert.deepEqual(clocks(a,3.9),[3.9,3.9-a]);
  assert.deepEqual(clocks(a,4),[0,0]);
}
assert.deepEqual(circuit(0),[0,0]);
near(circuit(PI)[0],5+5*Math.exp(-PI));
near(circuit(PI/4)[1],5*sqrt(2)*Math.exp(-PI/4));
for (let j=1; j<=160; j++) {
  const t = j*PI/80;
  near(circuit(t)[1],(circuit(t+1e-6)[0]-circuit(t-1e-6)[0])/2e-6,1e-8);
}
console.log("All seven diagrams agree with the lesson formulas.");
