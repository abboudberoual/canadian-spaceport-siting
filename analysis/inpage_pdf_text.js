// In-page PDF text extractor for the built-in browser (no external scripts).
// Usage: paste into javascript_tool on any tab, then: await __pdfText(url) -> {bytes, sha256, text}
// Then search with __pdfFind(regex). Handles FlateDecode streams, literal and hex strings, and
// ToUnicode CMaps (bfchar/bfrange, merged across the file, so mixed-font files can garble).
// Good enough to locate a passage; quote only what reads cleanly.
window.__pdfText = async (url) => {
  const buf = new Uint8Array(await (await fetch(url)).arrayBuffer());
  const hash = [...new Uint8Array(await crypto.subtle.digest('SHA-256', buf))].map(b => b.toString(16).padStart(2, '0')).join('');
  const latin = new TextDecoder('latin1').decode(buf);
  const inflate = async (u8) => {
    try {
      const ds = new DecompressionStream('deflate');
      const w = ds.writable.getWriter(); w.write(u8).catch(() => {}); w.close().catch(() => {});
      const chunks = []; const r = ds.readable.getReader();
      try { for (;;) { const { done, value } = await r.read(); if (done) break; chunks.push(value); } } catch (e) { }
      const n = chunks.reduce((a, c) => a + c.length, 0); const out = new Uint8Array(n); let o = 0;
      for (const c of chunks) { out.set(c, o); o += c.length; }
      return new TextDecoder('latin1').decode(out);
    } catch (e) { return ''; }
  };
  const streams = []; const re = /(?<!end)stream\r?\n/g; let m;
  while ((m = re.exec(latin))) {
    const start = m.index + m[0].length; const end = latin.indexOf('endstream', start);
    if (end < 0) break;
    const dict = latin.slice(Math.max(0, m.index - 400), m.index);
    const raw = buf.subarray(start, end);
    streams.push(/FlateDecode/.test(dict.slice(dict.lastIndexOf('<<'))) ? await inflate(raw) : latin.slice(start, end));
    re.lastIndex = end;
  }
  const cmap = {};
  for (const s of streams) {
    if (!/begincmap/.test(s)) continue;
    for (const b of s.matchAll(/beginbfchar([\s\S]*?)endbfchar/g))
      for (const p of b[1].matchAll(/<([0-9a-fA-F]+)>\s*<([0-9a-fA-F]+)>/g)) cmap[p[1].toLowerCase()] = hexU(p[2]);
    for (const b of s.matchAll(/beginbfrange([\s\S]*?)endbfrange/g))
      for (const p of b[1].matchAll(/<([0-9a-fA-F]+)>\s*<([0-9a-fA-F]+)>\s*<([0-9a-fA-F]+)>/g)) {
        const lo = parseInt(p[1], 16), hi = parseInt(p[2], 16), base = parseInt(p[3], 16), w = p[1].length;
        for (let c = lo; c <= hi && c - lo < 5000; c++) cmap[c.toString(16).padStart(w, '0')] = ((base + c - lo) <= 0x10FFFF ? String.fromCodePoint(base + c - lo) : '?');
      }
  }
  function hexU(h) { let s = ''; for (let i = 0; i + 4 <= h.length; i += 4) s += String.fromCharCode(parseInt(h.slice(i, i + 4), 16)); return s || String.fromCharCode(parseInt(h, 16)); }
  const decHex = (h) => {
    h = h.replace(/\s/g, '').toLowerCase();
    for (const w of [4, 2]) { let s = '', ok = true; for (let i = 0; i < h.length; i += w) { const c = cmap[h.slice(i, i + w)]; if (c === undefined) { ok = false; break; } s += c; } if (ok && h.length % w === 0) return s; }
    let s = ''; for (let i = 0; i < h.length; i += 2) s += String.fromCharCode(parseInt(h.slice(i, i + 2), 16)); return s;
  };
  const decLit = (s) => {
    s = s.replace(/\\([nrtbf()\\]|[0-7]{1,3})/g, (x, g) => /[0-7]/.test(g[0]) ? String.fromCharCode(parseInt(g, 8)) : ({ n: '\n', r: '', t: ' ', b: '', f: '' }[g] ?? g));
    if (Object.keys(cmap).length && [...s].every(ch => cmap[ch.charCodeAt(0).toString(16).padStart(2, '0')] !== undefined))
      return [...s].map(ch => cmap[ch.charCodeAt(0).toString(16).padStart(2, '0')]).join('');
    return s;
  };
  let text = '';
  for (const s of streams) {
    if (!/\b(Tj|TJ|')\b/.test(s) || /begincmap/.test(s)) continue;
    for (const blk of s.matchAll(/BT([\s\S]*?)ET/g)) {
      for (const op of blk[1].matchAll(/(\[(?:[^\]\\]|\\.)*\]\s*TJ|\((?:[^)\\]|\\.)*\)\s*(?:Tj|')|<[0-9a-fA-F\s]*>\s*Tj|T\*|-?[\d.]+\s+-?[\d.]+\s+T[dD])/g)) {
        const t = op[0];
        if (/^T\*|T[dD]$/.test(t)) { text += ' '; continue; }
        for (const p of t.matchAll(/\(((?:[^)\\]|\\.)*)\)|<([0-9a-fA-F\s]*)>|(-?\d{3,})/g)) {
          if (p[1] !== undefined) text += decLit(p[1]); else if (p[2] !== undefined) text += decHex(p[2]); else if (Math.abs(+p[3]) > 180) text += ' ';
        }
      }
      text += '\n';
    }
  }
  window.__pdf = text.replace(/[ \t]+/g, ' ');
  return { bytes: buf.length, sha256: hash, chars: window.__pdf.length, head: window.__pdf.slice(0, 300) };
};
window.__pdfFind = (re, n = 4, w = 250) => { const t = window.__pdf.replace(/\s+/g, ' '); const out = []; let m; const r = new RegExp(re, 'gi'); while ((m = r.exec(t)) && out.length < n) out.push(t.slice(Math.max(0, m.index - w), m.index + w)); return out; };
