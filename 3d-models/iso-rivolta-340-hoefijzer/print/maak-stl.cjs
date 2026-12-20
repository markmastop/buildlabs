'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const T = process.argv[2] ? require(path.resolve(process.argv[2])) : require('three');
assert.equal(T.REVISION, '128', 'Gebruik three@0.128.0, net als de viewer.');

// Lees alleen de lokale modelbron, zonder de browsercode of de CDN-scripts.
const html = fs.readFileSync(path.join(__dirname, '../index.html'), 'utf8');
const bron = html.match(/<script id="hoefijzer-model">([\s\S]*?)<\/script>/);
assert(bron, 'Modelbron ontbreekt in index.html.');
const maakHoefijzer = vm.runInNewContext(bron[1] + '\nmaakHoefijzer', {}, { filename: 'index.html' });
const model = maakHoefijzer(T);
model.computeBoundingBox();

// Van cm naar mm. De montagevlakken van de twee voeten liggen op het printbed.
const pos = model.attributes.position;
const punten = Array.from({ length: pos.count }, (_, i) => new T.Vector3(
  Math.fround(10 * pos.getX(i)),
  Math.fround(10 * pos.getY(i)),
  Math.fround(10 * (pos.getZ(i) - model.boundingBox.min.z))
));
const maten = new T.Box3().setFromPoints(punten).getSize(new T.Vector3());
assert.deepEqual(maten.toArray().map(Math.round), [85, 150, 57], 'Controleer de schaal van het hoefijzer.');

const index = model.index.array;
const bestand = 'iso-rivolta-340-hoefijzer-v3.stl';
const stl = Buffer.alloc(84 + 50 * index.length / 3);
stl.write('Build Labs | Iso Rivolta 340 | Hoefijzer v3 | mm');
stl.writeUInt32LE(index.length / 3, 80);
let offset = 84;
for (let i = 0; i < index.length; i += 3) {
  const a = punten[index[i]], b = punten[index[i+1]], c = punten[index[i+2]];
  const normaal = T.Triangle.getNormal(a, b, c, new T.Vector3());
  assert(normaal.lengthSq() > 0, 'Driehoek zonder oppervlak.');
  for (const v of [normaal, a, b, c]) {
    for (const getal of v.toArray()) offset = stl.writeFloatLE(getal, offset);
  }
  offset += 2; // Leeg attribuutveld van deze driehoek.
}
fs.writeFileSync(path.join(__dirname, bestand), stl);
console.log(bestand, index.length / 3, 'driehoeken,', maten.toArray().map(n => n.toFixed(2)).join(' × '), 'mm');
