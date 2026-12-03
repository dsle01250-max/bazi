// Verify the identity of the four source facsimiles, not the historical reading.
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {join} from 'node:path';
import assert from 'node:assert/strict';
const [witness, directory] = process.argv.slice(2);
if (!witness || !directory) throw Error('Usage: node verify.mjs witness.json scan-directory');
const {plates} = JSON.parse(readFileSync(witness, 'utf8'));
assert.deepEqual(plates.map(p => p.plate), ['01','02','03','08']);
const results = plates.map(({plate, sha256}) => {
  const actual = createHash('sha256').update(readFileSync(join(directory, 'p4071-' + plate + '.jpg'))).digest('hex');
  assert.equal(actual, sha256, 'Source image mismatch: ' + plate);
  return {plate, sha256:actual, match:true};
});
console.log(JSON.stringify({scope:'Facsimile byte identity only; no historical calculation',results},null,2));
