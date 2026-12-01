'use strict';

const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');

const evidence = join(__dirname, '..', '原始证据', 'GZ430_五姓宅神与十二神证据_codex.md');
const source = readFileSync(evidence, 'utf8').match(/^\x60\x60\x60json\r?\n([\s\S]+?)^\x60\x60\x60\s*$/m);
assert.ok(source, 'Missing frozen source tables');
const inputs = JSON.parse(source[1]);
const branches = [...'子丑寅卯辰巳午未申酉戌亥'];
const mod12 = x => ((x % 12) + 12) % 12;
function address(branch) {
  const index = branches.indexOf(branch);
  assert.notEqual(index, -1, 'Unknown branch: ' + branch);
  return index;
}

function compareAffine(from, to, steps, score) {
  const pairs = steps.flatMap(a => branches.map((_, b) => ({
    a, b, matches: from.reduce((count, value, i) =>
      count + Number(score(mod12(a * value + b), to[i])), 0)
  })));
  const best = Math.max(...pairs.map(row => row.matches));
  return { tested: pairs.length, best, maximizers: pairs.filter(row => row.matches === best) };
}

function groupInputs(from, to) {
  const byInput = new Map();
  from.forEach((value, i) => {
    if (!byInput.has(value)) byInput.set(value, new Map());
    const counts = byInput.get(value);
    counts.set(to[i], (counts.get(to[i]) ?? 0) + 1);
  });
  return [...byInput.values()].reduce((n, counts) => n + Math.max(...counts.values()), 0);
}

function rotateToDragon(order) {
  const i = order.indexOf('青龙');
  assert.notEqual(i, -1);
  return [...order.slice(i), ...order.slice(0, i)];
}

function getCycles(p) {
  const remaining = new Set(p);
  const cycles = [];
  for (const i of p.keys()) {
    if (!remaining.has(i)) continue;
    const cycle = [];
    let j = i;
    do {
      assert.ok(remaining.delete(j), 'Not a permutation');
      cycle.push(j);
      j = p[j];
    } while (j !== i);
    cycles.push(cycle);
  }
  return cycles;
}
function gcd(a, b) {
  while (b) [a, b] = [b, a % b];
  return a;
}

const table = inputs.address_rows.map(row => row.map(address));
const A = table.map(row => row[0]);
const W = inputs.white_tiger.map(row => address(row.branch));
const projected = A.map(a => [0, -4, 4, -2].map(offset => mod12(a + offset)));
const addressHits = table.reduce((n, row, i) =>
  n + row.filter((v, j) => v === projected[i][j]).length, 0);
assert.equal(table.length, inputs.surnames.length);
assert.equal(W.length, A.length);

const normalize = label => inputs.label_equivalences[label] ?? label;
const old = rotateToDragon(inputs.almanac_order);
const revised = rotateToDragon(inputs.dunhuang_order).map(normalize);
const P = old.map(label => revised.indexOf(label));
assert.deepEqual(P.slice().sort((a, b) => a - b), [...old.keys()]);
const indices = [...P.keys()];
const cycles = getCycles(P);
const order = cycles.reduce((n, cycle) => n * cycle.length / gcd(n, cycle.length), 1);
const affine = [1, 5, 7, 11];
const rotationReflection = [1, 11];
const same = (a, b) => a === b;
const full = compareAffine(indices, P, affine, same);
const ring = compareAffine(indices, P, rotationReflection, same);
const tiger = compareAffine(A, W, rotationReflection, same);
const oldYellow = new Set(inputs.yellow_labels.map(label => old.indexOf(label)));
const newYellow = new Set([...oldYellow].map(index => P[index]));
const binary = compareAffine(indices, indices, affine,
  (a, i) => newYellow.has(a) === oldYellow.has(i));
const groups = [[11, 0, 1], [2, 3, 4], [5, 6, 7], [8, 9, 10]].map(group =>
  group.map(i => P[i]).sort((a, b) => a - b));
const contiguous = groups.map(group => group.some(i =>
  [0, 1, 2].every(offset => group.includes(mod12(i + offset)))));
assert.deepEqual([addressHits, tiger.best, groupInputs(A, W)], [20, 2, 4]);
assert.deepEqual(P, [0, 2, 3, 1, 4, 5, 8, 6, 9, 7, 11, 10]);
assert.deepEqual([full.best, ring.best, binary.best, order], [4, 4, 8, 12]);
assert.ok(contiguous.every(value => !value));
assert.equal(compareAffine(indices, indices, affine, same).best, 12);
assert.ok(full.maximizers.some(({ a, b }) => a === 1 && b === 1));

console.log(JSON.stringify({
  scope: 'E1 replay of published transcriptions',
  address: { surnames: inputs.surnames, A, observed: table, projected,
    matchedFields: addressHits, totalFields: 20, nonAnchorMatches: addressHits - A.length,
    distinctTuples: new Set(table.map(row => row.join(','))).size },
  whiteTiger: { W, offsets: W.map((w, i) => mod12(w - A[i])),
    rotationReflection: tiger, anyFunctionMax: groupInputs(A, W) },
  permutation: { P, cycles, order, affine: full, rotationReflection: ring,
    identityMatches: P.filter((v, i) => v === i).length,
    dragonTigerDistance: [old.indexOf('白虎'), P[old.indexOf('白虎')]],
    yellowIndices: { old: [...oldYellow].sort((a, b) => a - b),
      revised: [...newYellow].sort((a, b) => a - b) },
    binary, groups, contiguous }
}, null, 2));
