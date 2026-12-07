// Checks a bug report made with the bug form and lists what is missing.
// Used by .github/workflows/issue-check.yml. Plain function, so tests can call it with node.
//
// checkIssue({ title, body, latest }) -> { notes: [string], labels: { add: [], remove: [] } }
// latest: newest release version without the "v" (for example "1.7.7"), or null.

'use strict';

// Sections of an issue form body: "### Label\n\nvalue". GitHub writes "_No response_" for empty fields.
function sections(body) {
    const out = {};
    const parts = String(body || '').split(/^### /m);
    for (const p of parts) {
        const nl = p.indexOf('\n');
        if (nl < 0) continue;
        const key = p.slice(0, nl).trim().toLowerCase();
        let val = p.slice(nl + 1).trim();
        if (val === '_No response_') val = '';
        out[key] = val;
    }
    return out;
}

// Text inside a ``` block, or the value as it is.
function codeText(v) {
    const m = /```[a-z]*\n([\s\S]*?)```/i.exec(v || '');
    return (m ? m[1] : v || '').trim();
}

function cmpVersion(a, b) {
    const pa = a.split('.').map(Number), pb = b.split('.').map(Number);
    for (let i = 0; i < 3; i++) {
        const d = (pa[i] || 0) - (pb[i] || 0);
        if (d) return d;
    }
    return 0;
}

function checkIssue({ title, body, latest }) {
    const s = sections(body);
    const notes = [], add = [], remove = [];
    const t = String(title || '').trim();

    // Title
    if (/^\[bug\]\s*<model name>/i.test(t) || /<short problem>/i.test(t)) {
        notes.push('the title still has the placeholder text, change it to the model name and the problem, like `[Bug] Arrow Type: stretched triangles`');
    } else if (/^\[bug\]\s*$/i.test(t)) {
        notes.push('the title is only `[Bug]`, add the model name and what goes wrong');
    }

    // Model link
    const link = s['model link'] || '';
    if (!/sketchfab\.com\/(3d-models|models)\//i.test(link)) {
        notes.push('no sketchfab model link, its needed to test the same model');
        add.push('needs-model-link');
    } else {
        remove.push('needs-model-link');
    }

    // Script version
    const ver = (/(\d+\.\d+(?:\.\d+)?)/.exec(s['script version'] || '') || [])[1];
    if (latest && ver && cmpVersion(ver, latest) < 0) {
        notes.push(`you are on ${ver}, the newest is ${latest}. Update first through script manager and a "Check for userscript updates" feature or update manually, it might already be fixed`);
    }

    // Console log
    const log = codeText(s['console log']);
    const ripper = (log.match(/\[Ripper\]/g) || []).length;
    let logOk = false;
    if (!log) {
        notes.push('the console log is empty. open the console through F12, Console tab then type `[Ripper]` in the filter box, export again and paste all the lines');
    } else if (!ripper) {
        notes.push(/error/i.test(log)
            ? 'the log only has errors in it, not the `[Ripper]` lines. Those show what the script found in the model, so type `[Ripper]` in the console filter and paste everything from `[Ripper] init` to `export done`'
            : 'the log has no `[Ripper]` lines. Type `[Ripper]` in the console filter, export again and paste everything from `[Ripper] init` to `export done`');
    } else if (!/\[Ripper\] export (started|done|failed)/.test(log) && !/freeze|crash|panel/i.test(s['problem area'] || '')) {
        // A freeze or a panel problem can happen before any export, so no export lines are needed there.
        notes.push('the log stops before the export. keep the console open while you export, so the export lines are in it too');
    } else {
        logOk = true;
    }
    if (logOk) remove.push('needs-log'); else add.push('needs-log');

    // Screenshots for problems you can see
    const area = (s['problem area'] || '').toLowerCase();
    const visual = /geometry|textures|animation|skeleton/.test(area);
    const hasImage = /!\[[^\]]*\]\(|<img\s|user-attachments\/assets/i.test(body || '');
    if (visual && !hasImage) {
        const where = (s['where you see the problem'] || '').replace(/\s*\(.*\)$/, '') || 'blender or the gltf viewer';
        notes.push(`screenshots help a lot for this kind of problem: one of the model on sketchfab and one in ${where}, from about the same angle`);
    }

    return { notes, labels: { add, remove } };
}

module.exports = { checkIssue, sections };
