"""Merge the reviewed link-only pack without replacing the existing catalog."""
from pathlib import Path
import json, subprocess, sys
R = Path(__file__).resolve().parents[1]
path = R / 'catalog/assets.json'
existing = json.loads(path.read_text())
additions = json.loads((R / 'packs/futures-production-2026-12-07.json').read_text())
by_id = {row['id']: row for row in existing}
assert len(by_id) == len(existing), 'Existing catalog contains duplicate IDs'
for row in additions:
    assert row['product'] == 'futures' and row['status'] == 'reference'
    assert 'file' not in row and row['rights'].startswith('Link-only.')
    assert row['id'] not in by_id or by_id[row['id']] == row, 'Conflicting ID: ' + row['id']
merged = existing + [row for row in additions if row['id'] not in by_id]
if merged != existing:
    path.write_text(json.dumps(merged, indent=2, ensure_ascii=False) + '\n')
subprocess.run([sys.executable, str(R / 'tools/build.py')], check=True)
print(f'Added {len(merged)-len(existing)} Futures references; preserved {len(existing)} existing records.')
