#!/usr/bin/env node
// Synthetic FINRA weekly Treasury TRACE admission fixtures only.
// Inputs carry a conservative, externally attested availability timestamp.
// A nominal Tuesday/Wednesday release schedule cannot supply that field.
import assert from 'node:assert/strict';

const FIRST_PUBLIC_DATE_FLOOR = Date.parse('2020-03-10T00:00:00Z');
const CUTOFF = Date.parse('2022-01-01T00:00:00Z');
const SOURCE = 'original-weekly-finra';
const fields = ['onInterdealer', 'onCustomer', 'offInterdealer', 'offCustomer'];

export function qualify(row, origin) {
  const t = Date.parse(origin);
  const a = Date.parse(row.availableUpperBound);
  const w = Date.parse(row.weekStart + 'T00:00:00Z');
  const end = Date.parse(row.weekEndExclusive + 'T00:00:00Z');
  if (![t, a, w, end].every(Number.isFinite) || t >= CUTOFF) return null;
  if (row.schema !== SOURCE || !['captured-edition', 'dated-edition-conservative'].includes(row.evidence)) return null;
  if (a < FIRST_PUBLIC_DATE_FLOOR || a <= end || a >= t) return null;
  if (new Date(w).getUTCDay() !== 1 || end - w !== 7 * 86400000) return null;
  if (row.bucket !== 'nominal-7-to-10y' || row.units !== 'consistent-source-units') return null;
  if (fields.some(k => !Number.isFinite(row[k]) || row[k] < 0)) return null;
  const inter = row.onInterdealer + row.offInterdealer;
  const customer = row.onCustomer + row.offCustomer;
  if (inter <= 0 || customer <= 0) return null;
  return {interdealer: row.offInterdealer / inter, customer: row.offCustomer / customer,
    combined: (row.offInterdealer + row.offCustomer) / (inter + customer)};
}

const entry = {schema: SOURCE, evidence: 'captured-edition', availableUpperBound: '2021-01-12T19:00:00Z',
  weekStart: '2021-01-04', weekEndExclusive: '2021-01-11', bucket: 'nominal-7-to-10y',
  units: 'consistent-source-units', onInterdealer: 8, onCustomer: 3, offInterdealer: 2, offCustomer: 1};
const run = (change={}, origin='2021-01-12T20:00:00Z') => qualify({...entry,...change},origin);
assert.deepEqual(run(), {interdealer: .2, customer: .25, combined: 3/14});
assert.equal(run({},'2021-01-12T19:00:00Z'), null);
assert.equal(run({evidence:'scheduled-only'}), null);
assert.equal(run({evidence:'retrospective-export'}), null);
assert.equal(run({schema:'daily-2023'}), null);
assert.equal(run({},'2022-01-01T00:00:00Z'), null);
assert.equal(run({availableUpperBound:'2020-03-09T23:59:59Z',weekStart:'2019-12-02',weekEndExclusive:'2019-12-09'}), null);
assert.equal(run({availableUpperBound:'2021-01-10T23:59:59Z'}), null);
assert.equal(run({weekEndExclusive:'2021-01-10'}), null);
assert.equal(run({onInterdealer:0,offInterdealer:0}), null);
assert.equal(run({offCustomer:-1}), null);
assert.equal(run({bucket:'pooled-maturity'}), null);
console.log('PASS: 12 synthetic admission fixtures');
