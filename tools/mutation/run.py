"""Mutation check for the test suite.

Each entry breaks one behavior of the userscript on purpose (old text -> new text) and runs the
tests against that copy. A good suite fails for every entry. "SURVIVED" means that no test noticed
the break: add or fix a test, or record why the change has no effect (see the notes below).

Run from the repo root: python3 tools/mutation/run.py [name ...]
Needs the same setup as the tests (tests/README.md). CHROME_PATH is passed through if set.

Notes:
- no_second_flush survives. The texture wait counts a texture only when its file exists
  (textureReadiness uses _blobForUrl), so it already waits for the encoding. The second flush stays
  as a safety net for a readback that comes when the wait ends.
"""
import os, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = open(f'{ROOT}/src/Sketchfab-ripper.user.js').read()
M = [
 ('no_flip', 'for (let y = 0; y < hh; ++y) {', 'for (let y = 0; y < 0; ++y) {'),
 ('flush_noop', 'const jobs = _idleJobs.splice(0);', 'const jobs = [];'),
 ('no_second_flush', '.then(() => flushIdleWork())   // readbacks', '.then(() => 0)   // readbacks'),
 ('never_encode_idle', 'else queueIdle(() => encodeReadback(url, data, width, height));', 'else 0;'),
 ('eager_plain_fetch', 'ent.queued = true;', 'ent.queued = true; ent.fetching = fetchPlainTexture(url_image, ent);'),
 ('never_queue_plain', 'if (!ent.fetching && !ent.queued && !ent.dataURL && isPlainImage(ent, obr)) {', 'if (false) {'),
 ('draw_offset_ignored', 'if (off > 0) first = Math.floor(off / bpe);', 'if (off > 0) first = 0;'),
 ('no_centre', 'if (CONFIG.CENTRE_AT_ORIGIN) centreScene(gltf, binAll);', 'if (false) centreScene(gltf, binAll);'),
 ('centre_minmax_only', 'dv.setFloat32(o + k * 4, dv.getFloat32(o + k * 4, true) + l[k], true)', '0'),
 ('nearest_wrong', 'magFilter: 9728', 'magFilter: 9729'),
 ('variant_smaller', 'if (!isSmall && bestArea < (e.width || 0) * (e.height || 0)) {', 'if (false) {'),
 ('sandbox_ignored', "        if (pageAccess() === false) return;   // sandbox: leave the viewer", "        // removed"),
 ('slivers_on_by_default', 'DROP_STRIP_SLIVERS: false,', 'DROP_STRIP_SLIVERS: true,'),
 ('jpeg_as_png', "const ext = /\\.(jpe?g)(?:\\?|$)/i.test(url) ? '.jpg' : '.png';", "const ext = '.png';"),
 ('keyed_downloaded', 'return known && !imageHasKey(chosen, ent);', 'return !!chosen.url;'),
 ('timing_log_gone', "`(download ${", "`(dl ${"),
]
only = sys.argv[1:]
for name, old, new in M:
    if only and name not in only: continue
    n = SRC.count(old)
    if n != 1: print(f'{name:24} SKIP (target found {n}x)'); continue
    d = tempfile.mkdtemp(); p = f'{d}/s.user.js'; open(p, 'w').write(SRC.replace(old, new, 1))
    r = subprocess.run(['python3', '-m', 'pytest', 'tests', '-q', '-x', '-p', 'no:cacheprovider'], cwd=ROOT,
                       env={**os.environ, 'RIPPER_SCRIPT': p},
                       capture_output=True, text=True)
    fails = [l for l in r.stdout.splitlines() if l.startswith('FAILED')]
    print(f'{name:24} {"caught  " + fails[0][7:80] if r.returncode else "SURVIVED (all tests green)"}', flush=True)
