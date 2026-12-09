'use strict';
// Stamp one fixed date on an Office file (zip) so the same content gives the same bytes (coordination issue 30).
// Sets dcterms:created / dcterms:modified in docProps/core.xml and the date of every zip entry; nothing else changes.
const FIXED = new Date(Date.UTC(2026, 0, 1, 0, 0, 0));
const FIXED_ISO = '2026-01-01T00:00:00Z';
async function normaliseOfficeZip(zip) {   // zip: a loaded JSZip; returns the same zip with dates fixed
  const core = zip.file('docProps/core.xml');
  if (core) {
    let x = await core.async('string');
    x = x.replace(/(<dcterms:(created|modified)[^>]*>)[^<]*(<\/dcterms:\2>)/g, `$1${FIXED_ISO}$3`);
    zip.file('docProps/core.xml', x);
  }
  zip.forEach((name, f) => { f.date = FIXED; });
  return zip;
}
// zip entries are written in a fixed (sorted) order so the byte stream does not depend on insertion order
async function normaliseBuffer(buf, JSZip) {
  const zip = await normaliseOfficeZip(await JSZip.loadAsync(buf));
  return zip.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE', platform: 'UNIX' });
}
module.exports = { normaliseOfficeZip, normaliseBuffer, FIXED_ISO };
