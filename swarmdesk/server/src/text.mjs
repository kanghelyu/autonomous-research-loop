const STOPWORDS = new Set([
  'a', 'an', 'the', 'of', 'for', 'and', 'or', 'to', 'in', 'on', 'is', 'are',
  'be', 'that', 'this', 'with', 'as', 'by', 'it', 'its', 'all', 'any', 'every',
]);

export function tokenize(text) {
  return String(text ?? '')
    .toLowerCase()
    .replace(/[`*_>#]/g, ' ')
    .split(/[^a-z0-9α-ω≤≥≠→↔+\-*/.]+/iu)
    .map((token) => token.replace(/^[.\-/*]+|[.\-/*]+$/g, ''))
    .filter((token) => token && !STOPWORDS.has(token));
}

function lcsMatrix(a, b) {
  const rows = a.length + 1;
  const cols = b.length + 1;
  const table = Array.from({ length: rows }, () => new Uint16Array(cols));
  for (let i = 1; i < rows; i += 1) {
    for (let j = 1; j < cols; j += 1) {
      table[i][j] =
        a[i - 1] === b[j - 1]
          ? table[i - 1][j - 1] + 1
          : Math.max(table[i - 1][j], table[i][j - 1]);
    }
  }
  return table;
}

export function similarity(left, right) {
  const a = tokenize(left);
  const b = tokenize(right);
  if (!a.length && !b.length) return 1;
  if (!a.length || !b.length) return 0;
  const table = lcsMatrix(a, b);
  return Number((table[a.length][b.length] / Math.max(a.length, b.length)).toFixed(3));
}

export function wordDiff(left, right) {
  const a = String(left ?? '').split(/(\s+)/).filter(Boolean);
  const b = String(right ?? '').split(/(\s+)/).filter(Boolean);
  const table = lcsMatrix(a, b);
  const out = [];
  let i = a.length;
  let j = b.length;
  while (i > 0 || j > 0) {
    if (i > 0 && j > 0 && a[i - 1] === b[j - 1]) {
      out.push({ type: 'same', value: a[i - 1] });
      i -= 1;
      j -= 1;
    } else if (j > 0 && (i === 0 || table[i][j - 1] >= table[i - 1][j])) {
      out.push({ type: 'add', value: b[j - 1] });
      j -= 1;
    } else {
      out.push({ type: 'del', value: a[i - 1] });
      i -= 1;
    }
  }
  return out.reverse();
}
