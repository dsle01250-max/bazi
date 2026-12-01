'use strict';

// Codex review of the frozen GZ394 model.
const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');

const categories = ['成', '违', '逆', '灭', '魔'];
const source = join(__dirname, '..', '研究整理',
  'GZ394_局部删除与择日多表合并反例_chatgpt.md');
const bit = index => 1n << BigInt(index);

function count(mask) {
  let size = 0;
  for (; mask; mask &= mask - 1n) size++;
  return size;
}

function readTables(path) {
  const lines = readFileSync(path, 'utf8').split(/\r?\n/);
  const b = lines.find(line => line.startsWith('B沿'));
  const w = lines.find(line => line.startsWith('W='));
  assert.ok(b && b.includes('B=') && w, 'Missing GZ394 table declarations');
  const target = JSON.parse(b.slice(b.lastIndexOf('B=') + 2));
  const witnesses = JSON.parse(w.slice(2));
  assert.equal(target.length, categories.length);
  assert.equal(witnesses.length, categories.length);
  assert.ok(target.every(row => row.length === 7 &&
    row.every(cell => typeof cell === 'string')));
  assert.ok(witnesses.every(rows => rows.length && rows.every(row =>
    typeof row === 'string' && [...row].length === 7)));
  return { target, witnesses };
}

function model(target, witnesses) {
  const targets = new Map();
  target.forEach((cells, category) => cells.forEach((cell, day) => {
    for (const lodge of cell) {
      const label = `${category}:${day}:${lodge}`;
      assert.ok(!targets.has(label), `Repeated target: ${label}`);
      targets.set(label, bit(targets.size));
    }
  }));

  const labelsByKey = new Map();
  const triples = new Set();
  const rows = witnesses.flatMap((entries, category) => entries.map((entry, index) => {
    const keys = new Set(Array.from(entry, (lodge, day) => `${day}:${lodge}`));
    let hits = 0n;
    for (const key of keys) {
      labelsByKey.set(key, (labelsByKey.get(key) ?? 0n) | bit(category));
      const label = `${category}:${key}`;
      triples.add(label);
      hits |= targets.get(label) ?? 0n;
    }
    return { category, index, keys, hits };
  }));

  const conflicts = rows.map(row => rows.reduce((mask, other, index) => {
    const clash = row.category !== other.category &&
      [...row.keys].some(key => other.keys.has(key));
    return clash ? mask | bit(index) : mask;
  }, 0n));

  return {
    rows, conflicts,
    targetCount: targets.size,
    unionTriples: triples.size,
    unionHits: count(rows.reduce((mask, row) => mask | row.hits, 0n)),
    crossCategoryKeys: [...labelsByKey.values()].filter(mask => count(mask) > 1).length
  };
}

function bestCompatible(model, categoryCount) {
  const { rows, conflicts } = model;
  const allCategories = bit(categoryCount) - 1n;
  const remainingHits = Array(rows.length + 1).fill(0n);
  const remainingCategories = Array(rows.length + 1).fill(0n);
  for (let i = rows.length - 1; i >= 0; i--) {
    remainingHits[i] = remainingHits[i + 1] | rows[i].hits;
    remainingCategories[i] = remainingCategories[i + 1] | bit(rows[i].category);
  }

  const selected = [];
  let best = null;
  function search(i, blocked, hits, includedCategories) {
    if ((includedCategories | remainingCategories[i]) !== allCategories) return;
    // Ignoring conflicts gives an upper bound for any completion of this subset.
    if (best && count(hits | remainingHits[i]) < best.hits) return;
    if (i === rows.length) {
      const score = count(hits);
      if (!best || score > best.hits ||
          (score === best.hits && selected.length < best.rows.length)) {
        best = { hits: score, rows: selected.slice(), ties: 1 };
      } else if (score === best.hits && selected.length === best.rows.length) {
        best.ties++;
      }
      return;
    }

    if (!(blocked & bit(i))) {
      const row = rows[i];
      selected.push(`${row.category + 1}.${row.index + 1}`);
      search(i + 1, blocked | conflicts[i], hits | row.hits,
        includedCategories | bit(row.category));
      selected.pop();
    }
    search(i + 1, blocked, hits, includedCategories);
  }

  search(0, 0n, 0n, 0n);
  return best;
}

function checkControls() {
  const target = [['a'], ['b']];
  const agree = model(target, [['a', 'a'], ['b']]);
  const agreeBest = bestCompatible(agree, target.length);
  assert.deepEqual(agreeBest, { hits: 2, rows: ['1.1', '2.1'], ties: 2 });
  const conflict = model(target, [['a'], ['a']]);
  assert.equal(conflict.crossCategoryKeys, 1);
  assert.equal(bestCompatible(conflict, target.length), null);
}

function summarize(target, witnesses) {
  const result = model(target, witnesses);
  const best = bestCompatible(result, categories.length);
  assert.ok(best, 'Every category requires at least one compatible row');
  return {
    target: result.targetCount,
    unionHits: result.unionHits,
    unionExtras: result.unionTriples - result.unionHits,
    crossCategoryKeys: result.crossCategoryKeys,
    compatibleHits: best.hits,
    minRows: best.rows.length,
    tiedSelections: best.ties,
    rows: best.rows
  };
}

checkControls();
const { target, witnesses } = readTables(process.argv[2] ?? source);
const literal = summarize(target, witnesses);
const alternate = witnesses.map(rows => rows.slice());
assert.ok(alternate[2][1].startsWith('虚'));
alternate[2][1] = '危' + alternate[2][1].slice(1);
const alternateReading = summarize(target, alternate);

const expected = {
  target: 49, unionHits: 43, unionExtras: 63, crossCategoryKeys: 18,
  compatibleHits: 37, minRows: 11, tiedSelections: 1,
  rows: ['1.1', '1.2', '1.4', '1.6', '2.4', '2.5', '3.1', '4.1', '5.2', '5.4', '5.5']
};
assert.deepEqual(literal, expected);
assert.deepEqual(alternateReading, { ...expected, unionExtras: 62, crossCategoryKeys: 17 });
console.log(JSON.stringify({ literal, alternateReading }, null, 2));
