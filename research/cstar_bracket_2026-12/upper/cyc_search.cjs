// Float (binary64) local search for cyclic words of the marks (i/n)^p,
// i = 1..n, p = 1 (default) or 2.
//
// Untrusted exploration: nothing printed here is evidence.  The output word
// is turned into an exact certificate by make_cyclic_certificate.py and
// checked by verify_cyclic_certificate.py.
//
// Model.  A cyclic word is a cyclic order of the labels 1..n; label i has
// sign s_i = (i/n)^(p/2) and two points need distance >= s_i s_j on both arcs.
// For a fixed cyclic order the least circumference is the growth per period
// of the periodic recursion  x_k = max_{p<k} (x_p + s_p s_k).  The search
// keeps the increments d[v] = x_v - x_prev(v) of the periodic steady state
// in a doubly linked list and re-evaluates a move locally: a predecessor at
// distance >= 1 cannot constrain anything (all weights are <= 1), so once a
// stretch of increments of total length >= 1 is unchanged, everything after
// it is unchanged.
//
// Usage:
//   node cyc_search.cjs IN.json OUT.json [key=value ...]
// IN.json holds {"n": n, "order": [...]} (a line or cyclic word; any other
// key is ignored, the profile is set by power=); keys:
//   seed=1  proposals=2e7  T0=0  T1=0  rep=1  report=2e6  power=1
// The output file is rewritten at every report during plain descent.
// T0 > 0 switches on annealing: temperature T0 -> T1 over the first 80% of
// the proposals, plain descent afterwards.
// rep=q first replicates the word q times around the circle: the copy with
// shift r (0 <= r < q) carries the labels q*i - r, so that the n*q labels are
// used once each; the shifts run 0, 2, 4, ..., 5, 3, 1 so that neighbouring
// copies differ by at most 2.
"use strict";
const fs = require("node:fs");

function rng(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6D2B79F5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const args = process.argv.slice(2);
if (args.length < 2) {
  console.error("usage: node cyc_search.cjs IN.json OUT.json [key=value ...]");
  process.exit(2);
}
const opt = { seed: 1, proposals: 2e7, T0: 0, T1: 0, rep: 1, report: 2e6, power: 1 };
for (const kv of args.slice(2)) {
  const [key, value] = kv.split("=");
  if (!(key in opt)) throw Error("unknown option " + key);
  opt[key] = Number(value);
}
let input = JSON.parse(fs.readFileSync(args[0], "utf8"));
let word = input.order.slice();
if (opt.rep > 1) {
  const q = opt.rep, shifts = [];
  for (let r = 0; r < q; r += 2) shifts.push(r);
  for (let r = q - 1; r >= 0; r--) if (r % 2 === 1) shifts.push(r);
  const base = word;
  word = [];
  for (const r of shifts) for (const v of base) word.push(q * v - r);
}
const n = word.length;
{
  const seen = new Uint8Array(n + 1);
  for (const v of word) {
    if (!Number.isInteger(v) || v < 1 || v > n || seen[v]) throw Error("not a permutation");
    seen[v] = 1;
  }
}
const s = new Float64Array(n + 1);
if (opt.power !== 1 && opt.power !== 2) throw Error("power must be 1 or 2");
for (let i = 1; i <= n; i++) s[i] = opt.power === 2 ? i / n : Math.sqrt(i / n);
const next = new Int32Array(n + 1), prev = new Int32Array(n + 1);
const d = new Float64Array(n + 1);
for (let k = 0; k < n; k++) {
  const v = word[k], w = word[(k + 1) % n];
  next[v] = w; prev[w] = v;
}

function computeD(v) {
  const sv = s[v];
  let best = 0, dist = 0, p = prev[v];
  for (;;) {
    const c = sv * s[p] - dist;
    if (c > best) best = c;
    dist += d[p];
    if (sv - dist <= best) break;
    p = prev[p];
    if (p === v) break;
  }
  return best;
}

function settle() {
  // run the periodic recursion until the increments are stationary
  for (let sweep = 0; sweep < 1000; sweep++) {
    let change = 0, v = word[0];
    for (let k = 0; k < n; k++) {
      const nd = computeD(v);
      const diff = Math.abs(nd - d[v]);
      if (diff > change) change = diff;
      d[v] = nd;
      v = next[v];
    }
    if (change < 1e-13) return sweep;
  }
  throw Error("steady state not reached");
}
function total() {
  let sum = 0;
  for (let i = 1; i <= n; i++) sum += d[i];
  return sum;
}
for (let i = 1; i <= n; i++) d[i] = 0.44;
settle();
let lambda = total();

const TOL = 1e-12;
const stamp = new Int32Array(n + 1);
let moveId = 0;
const logNode = new Int32Array(4 * n + 64), logOld = new Float64Array(4 * n + 64);
let logLen = 0, wrapped = false;

function pass(start) {
  let v = start, run = 0, count = 0, delta = 0;
  for (;;) {
    const nd = computeD(v), od = d[v];
    if (stamp[v] === moveId) {
      run = 0;
      logNode[logLen] = v; logOld[logLen++] = od; d[v] = nd; delta += nd - od;
    } else if (Math.abs(nd - od) <= TOL) {
      run += od;
    } else {
      run = 0;
      logNode[logLen] = v; logOld[logLen++] = od; d[v] = nd; delta += nd - od;
    }
    if (run >= 1) break;
    v = next[v];
    if (++count > n + 8) { wrapped = true; break; }
  }
  return delta;
}
function undoValues() {
  while (logLen > 0) { logLen--; d[logNode[logLen]] = logOld[logLen]; }
}
function unlink(u) { const a = prev[u], b = next[u]; next[a] = b; prev[b] = a; }
function insertAfter(u, a) { const b = next[a]; next[a] = u; prev[u] = a; next[u] = b; prev[b] = u; }

// A move is recorded as (u, old predecessor of u, v, old predecessor of v)
// so that it can be undone by reinsertion.
function trySwap(u, v) {
  // exchange the places of u and v
  if (u === v) return null;
  if (next[v] === u) { const t = u; u = v; v = t; }
  moveId++; logLen = 0; wrapped = false;
  const pu = prev[u], pv = prev[v];
  let delta;
  if (next[u] === v) {
    if (pu === v) return null;            // n = 2
    unlink(u); insertAfter(u, v);
    stamp[u] = stamp[v] = moveId; stamp[next[u]] = moveId;
    delta = pass(v);
    return { delta, undo() { undoValues(); unlink(u); insertAfter(u, pu); } };
  }
  unlink(u); unlink(v);
  insertAfter(v, pu); insertAfter(u, pv);
  stamp[u] = stamp[v] = moveId;
  delta = pass(u);
  if (!wrapped) delta += pass(v);
  return { delta, undo() { undoValues(); unlink(u); unlink(v); insertAfter(u, pu); insertAfter(v, pv); } };
}
function tryMove(u, a) {
  // move u to the place right after a
  if (a === u || a === prev[u]) return null;
  moveId++; logLen = 0; wrapped = false;
  const pu = prev[u], after = next[u];
  unlink(u); insertAfter(u, a);
  stamp[u] = moveId; stamp[after] = moveId;
  let delta = pass(after);
  if (!wrapped) delta += pass(u);
  return { delta, undo() { undoValues(); unlink(u); insertAfter(u, pu); } };
}

function currentWord() {
  const out = new Array(n);
  let v = n;                       // start at the largest label
  for (let k = 0; k < n; k++) { out[k] = v; v = next[v]; }
  return out;
}

const rand = rng(opt.seed);
const pick = () => 1 + Math.floor(rand() * n);
function walk(u, steps) {
  let v = u;
  if (steps > 0) for (let i = 0; i < steps; i++) v = next[v];
  else for (let i = 0; i < -steps; i++) v = prev[v];
  return v;
}
const startLambda = lambda;
let accepted = 0;
const startTime = Date.now();
console.log(JSON.stringify({ n, start: lambda, C: lambda / (Math.PI * n) }));
for (let it = 1; it <= opt.proposals; it++) {
  // geometric cooling over the first 80% of the run, then plain descent
  const frac = it / (0.8 * opt.proposals);
  const T = opt.T0 === 0 || frac >= 1 ? 0 : opt.T0 * Math.pow(opt.T1 / opt.T0, frac);
  const u = pick();
  const mode = rand();
  let move;
  if (mode < 0.30) {
    // exchange with a label of similar size
    const r = 1 + Math.floor(rand() * 24);
    const v = rand() < 0.5 ? u + r : u - r;
    if (v < 1 || v > n) continue;
    move = trySwap(u, v);
  } else if (mode < 0.50) {
    // exchange with a neighbour in the word
    const steps = 1 + Math.floor(rand() * 6);
    move = trySwap(u, walk(u, rand() < 0.5 ? steps : -steps));
  } else if (mode < 0.60) {
    move = trySwap(u, pick());
  } else if (mode < 0.80) {
    // move to a nearby gap
    const steps = 1 + Math.floor(rand() * 8);
    move = tryMove(u, walk(u, rand() < 0.5 ? steps : -steps - 1));
  } else {
    // move a small label to a random gap
    const small = 1 + Math.floor(rand() * rand() * n);
    move = tryMove(small, pick());
  }
  if (!move) continue;
  if (wrapped) {
    // the perturbation went all the way round: evaluate from scratch
    undoValues();
    const keep = Float64Array.from(d);
    settle();
    move.delta = total() - lambda;
    const undoStructure = move.undo;
    move.undo = () => { undoStructure(); d.set(keep); };
  }
  const accept = move.delta <= 0 || (T > 0 && rand() < Math.exp(-move.delta / T));
  if (accept) {
    lambda += move.delta;
    accepted++;
  } else {
    move.undo();
  }
  if (it % opt.report === 0) {
    // refresh the steady state to remove accumulated rounding
    settle();
    lambda = total();
    console.log(JSON.stringify({ it, T, lambda, C: lambda / (Math.PI * n), accepted,
      seconds: (Date.now() - startTime) / 1000 }));
    if (T === 0) save();           // checkpoint (descent phase only)
  }
}
settle();
lambda = total();
function save() {
  fs.writeFileSync(args[1], JSON.stringify({ n, power: opt.power, order: currentWord(),
    float_circumference: lambda, float_C: lambda / (Math.PI * n),
    search: { program: "cyc_search.cjs", input_start: startLambda, options: opt } }) + "\n");
}
save();
console.log(JSON.stringify({ out: args[1], n, circumference: lambda,
  C: lambda / (Math.PI * n) }));
