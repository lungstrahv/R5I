'use strict';
// Optional, local word coverage. The caller supplies the allowed texts.
const fs = require('node:fs');
const { parseArgs } = require('node:util');

function coverage(docs, { maxDF = 1, pick = [], locale = 'en' } = {}) {
  if (!Number.isSafeInteger(maxDF) || maxDF < 1) throw Error('Use a positive integer for max-df');
  if (!Array.isArray(docs) || !docs.length) throw Error('Supply a nonempty array of documents');
  if (!['zh', 'en'].includes(locale) || !Intl.Segmenter?.supportedLocalesOf([locale]).length)
    throw Error('Use zh or en with Intl.Segmenter support for the chosen locale');
  if (!Array.isArray(pick) || !pick.every(t => typeof t === 'string' && t.trim()))
    throw Error('Use nonempty terms');
  const key = word => word.toLowerCase();
  const selected = new Set(pick.map(term => key(term.trim())));
  const words = new Intl.Segmenter(locale, {granularity: 'word'});
  const sentences = new Intl.Segmenter(locale, {granularity: 'sentence'});
  const ids = new Set(), index = new Map();
  for (const doc of docs) {
    const { id, text } = doc ?? {};
    if (typeof id !== 'string' || !id.trim() || ids.has(id)) throw Error('Each document needs a unique nonempty string ID');
    if (typeof text !== 'string' || !text.trim()) throw Error('Missing text for ' + id);
    ids.add(id);
    for (const {segment: line} of sentences.segment(text)) {
      const seen = new Set();
      for (const {segment: raw, isWordLike} of words.segment(line)) {
        if (!isWordLike || [...raw].length < 2) continue;
        const term = key(raw);
        if (!index.has(term)) index.set(term, {term, count: 0, ids: new Set(), sources: []});
        const e = index.get(term);
        e.ids.add(id);
        e.count++;
        if (!seen.has(term)) e.sources.push({id, sentence: line.trim()});
        seen.add(term);
      }
    }
  }
  const data = Array.from(index.values(), ({term, ids, count, sources}) =>
    ({term, df: ids.size, count, sources}));
  const max = data.reduce((n, row) => Math.max(n, row.df), 0);
  const top = data.filter(row => row.df === max).map(({term, df, count}) => ({term, df, count}));
  const candidates = data.filter(row => row.df < max && row.df <= maxDF);
  const chosen = candidates.filter(row => !selected.size || selected.has(row.term));
  const omitted = [...selected].filter(term => !index.has(term) || index.get(term).ids.size === max || index.get(term).ids.size > maxDF)
    .map(term => ({term, reason: !index.has(term) ? 'No such token' :
      index.get(term).ids.size === max ? 'Highest coverage' : 'Above the cutoff'}));
  return {documents: docs.length, vocabulary: index.size, top, maxDF,
    eligible: candidates.length, chosen, omitted};
}
module.exports = {coverage};
if (require.main === module) {
  try {
    const { values } = parseArgs({options: {
      'max-df': {type: 'string', default: '1'}, pick: {type: 'string', multiple: true},
      locale: {type: 'string'}
    }});
    if (!/^[0-9]+$/.test(values['max-df'])) throw Error('Use a positive integer for max-df');
    const input = fs.readFileSync(0, 'utf8').replace(/^\uFEFF/, '');
    const result = coverage(JSON.parse(input), {
      maxDF: Number(values['max-df']), pick: values.pick, locale: values.locale
    });
    console.log(JSON.stringify(result, null, 2));
  } catch (err) {
    console.error(err instanceof SyntaxError ? 'Supply UTF-8 JSON' : err.message);
    process.exitCode = 1;
  }
}
