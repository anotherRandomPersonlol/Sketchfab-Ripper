"""Checks of .github/scripts/issue-check.js (the automatic bug report comment). Needs node."""
import json, os, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GOOD = """### Model link

https://sketchfab.com/3d-models/x-1

### Script version

1.7.7

### Problem area

Geometry (missing parts, holes, stray triangles)

### Where you see the problem

Blender

### Console log

```text
[Ripper] init
[Ripper] export started (GLB)
[Ripper] export done: x.zip
```

### Screenshots

![a](https://github.com/user-attachments/assets/1)"""


def check(title, body, latest='1.7.7'):
    js = ("const {checkIssue}=require(process.argv[1]);"
          "console.log(JSON.stringify(checkIssue(JSON.parse(process.argv[2]))))")
    out = subprocess.check_output(['node', '-e', js, os.path.join(ROOT, '.github/scripts/issue-check.js'),
                                   json.dumps({'title': title, 'body': body, 'latest': latest})], text=True)
    return json.loads(out)


def test_complete_report_has_no_notes():
    r = check('[Bug] X: holes', GOOD)
    assert r['notes'] == [] and r['labels']['add'] == []


def test_placeholder_title_and_empty_log():
    r = check('[Bug] <model name>: <short problem>', GOOD.replace(GOOD[GOOD.index('```text'):GOOD.index('### Screenshots')], '_No response_\n\n'))
    assert any('placeholder' in n for n in r['notes'])
    assert any('log is empty' in n for n in r['notes'])
    assert 'needs-log' in r['labels']['add']


def test_errors_only_log():
    body = GOOD.replace('[Ripper] init\n[Ripper] export started (GLB)\n[Ripper] export done: x.zip', 'TypeError: Failed to fetch\n    at x (y.js:1)')
    r = check('[Bug] X: holes', body)
    assert any('only has errors' in n for n in r['notes'])


def test_old_version_missing_link_and_screenshots():
    body = GOOD.replace('https://sketchfab.com/3d-models/x-1', 'a dragon').replace('1.7.7', '1.7.5').replace('![a](https://github.com/user-attachments/assets/1)', '_No response_')
    r = check('[Bug] X: holes', body)
    text = ' '.join(r['notes'])
    assert 'model link' in text and '1.7.5' in text and 'screenshots' in text
    assert 'needs-model-link' in r['labels']['add']


def test_freeze_does_not_need_export_lines():
    body = GOOD.replace('Geometry (missing parts, holes, stray triangles)', 'Browser freeze, crash or high memory use').replace('[Ripper] export started (GLB)\n[Ripper] export done: x.zip', '[Ripper] patched a.js')
    assert check('[Bug] X: freeze', body)['notes'] == []
