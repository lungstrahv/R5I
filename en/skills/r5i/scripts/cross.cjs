'use strict';
// Candidate locations in attributed dialogue. Never infer meaning from a match.
const fs = require('node:fs');
const { parseArgs, TextDecoder } = require('node:util');

const label = s => typeof s === 'string' && s.length > 0 && s === s.trim();
const present = s => typeof s === 'string' && s.trim().length > 0;
const kindsOf = kinds => kinds.size === 1 ? kinds.values().next().value : 'mixed';

function signals(text, words) {
  // A token and an adjacent pair can name the same text in one turn.
  const found = new Map();
  function add(kind, key, form) {
    const tag = (kind === 'shape' ? 'shape:' : 'text:') + key;
    if (!found.has(tag)) found.set(tag, {key, kinds: new Set(), forms: new Set()});
    const match = found.get(tag);
    match.kinds.add(kind);
    match.forms.add(form);
  }
  let last = '';
  for (const {segment, isWordLike} of words.segment(text)) {
    const single = isWordLike && /^\p{Script=Han}$/u.test(segment);
    if (last && single) add('pair', last + segment, last + segment);
    last = single ? segment : '';
    if (isWordLike && [...segment].length > 1 && /\p{L}/u.test(segment))
      add('word', segment.normalize('NFC').toLowerCase(), segment);
  }

  // Allow a full stop after a ratio, but don't take the prefix of a decimal or path.
  const simple = /\\[dt]?frac\s*\{\s*([a-zA-Z0-9]+)\s*\}\s*\{\s*([a-zA-Z0-9]+)\s*\}|(?<![a-zA-Z0-9_./])([a-zA-Z0-9]+)\s*\/\s*([a-zA-Z0-9]+)(?![a-zA-Z0-9_/]|\.[a-zA-Z0-9_/])/g;
  for (const [form, n, d, left, right] of text.matchAll(simple)) {
    const fraction = (n ?? left) + '/' + (d ?? right);
    if (fraction.length > 16 || !/[a-zA-Z]/.test(fraction)) continue;
    const letters = new Map();
    const key = fraction.replace(/[a-zA-Z]/g, c => {
      if (!letters.has(c)) letters.set(c, String.fromCharCode(65 + letters.size));
      return letters.get(c);
    });
    add('shape', key, form);
  }
  return found;
}

function append(map, key, hit) {
  if (!map.has(key)) map.set(key, []);
  map.get(key).push(hit);
}

function cross(rows, {locale = "en"} = {}) {
  if (!Array.isArray(rows) || !rows.length) throw Error("Expected a nonempty array in chronological order");
  if (!['zh', 'en'].includes(locale) ||
      !globalThis.Intl?.Segmenter?.supportedLocalesOf([locale]).length)
    throw Error("Use zh or en with a Node.js build that supports the requested segmentation");
  const words = new Intl.Segmenter(locale, {granularity: 'word'});
  const prior = new Map(), buckets = new Map(), joins = [], returns = [], shifts = [];
  for (const row of rows) {
    if (!row || ![row.id, row.who, row.part].every(label) || !present(row.text) || prior.has(row.id))
      throw Error("Each passage needs a unique id and nonempty who, part and text. Do not pad IDs or labels with whitespace");
    const {id, who, part, text, act, to = [], quote = false} = row;
    if ((act !== undefined && !label(act)) || typeof quote !== 'boolean')
      throw Error("Invalid action or quote flag in passage " + id);
    if (!Array.isArray(to) || to.some(k => !prior.has(k)))
      throw Error("to can only refer to earlier passages. Check passage " + id);
    prior.set(id, {who, quote});
    // A quote can be replied to. Its words are not the poster's own.
    if (quote) continue;
    const targets = [...new Set(to)];
    const own = targets.filter(k => prior.get(k).who === who);
    const other = targets.filter(k => prior.get(k).who !== who);
    if (own.length && other.length) {
      const quoted = targets.filter(k => prior.get(k).quote);
      joins.push(quoted.length ? {id, own, other, quoted} : {id, own, other});
    }
    for (const [tag, {key, kinds, forms}] of signals(text, words)) {
      if (!buckets.has(tag)) buckets.set(tag, {key, speakers: new Map(), actions: new Map()});
      const {speakers, actions} = buckets.get(tag);
      const hit = {id, kind: kindsOf(kinds), forms: [...forms]};
      if (targets.length) hit.to = targets;
      append(speakers, who, {part, ...hit});
      if (act) append(actions, act, {who, ...hit});
    }
  }
  for (const {key, speakers, actions} of buckets.values()) {
    for (const [who, hits] of speakers) {
      if (hits.some(h => h.part !== hits[0].part))
        returns.push({kind: kindsOf(new Set(hits.map(h => h.kind))), key, who, hits});
    }
    if (actions.size > 1)
      shifts.push({key, uses: Array.from(actions, ([act, hits]) => ({act, hits}))});
  }
  return {joins, returns, shifts};
}
module.exports = {cross};

if (require.main === module) {
  try {
    const {values} = parseArgs({options: {locale: {type: 'string'}}});
    const text = new TextDecoder('utf-8', {fatal: true}).decode(fs.readFileSync(0));
    console.log(JSON.stringify(cross(JSON.parse(text), values)));
  } catch (err) {
    console.error(err instanceof SyntaxError || err.code === 'ERR_ENCODING_INVALID_ENCODED_DATA'
      ? "Expected UTF-8 JSON input" : err.message);
    process.exitCode = 1;
  }
}
