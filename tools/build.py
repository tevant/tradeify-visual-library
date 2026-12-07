from pathlib import Path
from html import escape
import hashlib,json,re,sys
R=Path(__file__).resolve().parents[1]
rows=json.loads((R/'catalog/assets.json').read_text())
seen=set()
cards=[]
for a in rows:
    i=a['id']; assert re.fullmatch('[a-z0-9-]+',i) and i not in seen,i; seen.add(i)
    assert a['product'] in {'futures','perps','fx','shared'} and a['status'] in {'canonical','reference','draft','retired'},i
    assert a['source'].startswith('https://') and all(a[x] for x in ['label','role','use','avoid']),i
    if a.get('file'):
        f=(R/a['file']).resolve()
        assert f.is_relative_to(R/'assets'/a['product']) and hashlib.sha256(f.read_bytes()).hexdigest()==a['sha256'],i
    else: assert a['status']!='canonical',i
    e={k:escape(str(v),quote=True) for k,v in a.items()}
    media=f'<img src="{e["file"]}" alt="{e["label"]}" loading="lazy">' if a.get('file') else '<span>Linked source</span>'
    download=f' · <a href="{e["file"]}" download>Download</a>' if a.get('file') else ''
    cards.append(f'<article data-product="{e["product"]}" data-role="{e["role"]}" data-status="{e["status"]}"><div class="media">{media}</div><div class="body"><small>{e["product"]} / {e["role"]} / {e["status"]}</small><h2>{e["label"]}</h2><p>{e["use"]}</p><p class="dim">{e["avoid"]}</p><a href="{e["source"]}">Original</a>{download}</div></article>')
def select(key,values):
    opts=''.join(f'<option value="{escape(x)}">{escape(x.title())}</option>' for x in values)
    return f'<select id="{key}" aria-label="{key.title()}"><option value="">All {key}s</option>{opts}</select>'
html='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Tradeify Visual Library</title><style>
:root{color:#eee;background:#0c0e11;color-scheme:dark;font:15px/1.5 system-ui,sans-serif}*{box-sizing:border-box}body{max-width:1340px;padding:45px 25px;margin:auto}h1{font-size:clamp(39px,7vw,78px);line-height:1;margin:5px 0 12px;letter-spacing:-.055em}p{margin:8px 0}a{color:#b9d6ff}nav{position:sticky;top:0;background:#0c0e11ed;display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding:16px 0;margin-top:15px}input,select{font:inherit;padding:8px;background:#171a1f;color:inherit;border:1px solid #2e3238;border-radius:7px;max-width:100%}main{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr));gap:14px}article{border:1px solid #292d35;border-radius:13px;background:#14171b;overflow:hidden}article[hidden]{display:none}.media{aspect-ratio:1.55;background:#090a0d;display:grid;place-items:center;color:#a5aab5;padding:12px}.media img{height:100%;width:100%;min-height:0;object-fit:contain}.body{padding:14px}.dim,small,#count{color:#acb0ba}small{text-transform:uppercase;font-size:.7rem;letter-spacing:.07em}h2{font-size:1.13rem;line-height:1.22;margin:6px 0}
</style><header><small>Internal artwork catalogue</small><h1>Tradeify Visual Library</h1><p>Find a small set of references for one product and one visual job.</p><a href="guide/generation.md">Rules</a> · <a href="prompts/visual-brief.md">Prompt template</a></header><nav aria-label="Filter assets"><input id="q" type="search" aria-label="Search artwork" placeholder="Search artwork">'''+select('product',['futures','perps','fx','shared'])+select('role',sorted({a['role'] for a in rows}))+select('status',['canonical','reference','draft','retired'])+'''<span id="count" aria-live="polite"></span></nav><main>'''+''.join(cards)+'''</main><script>
const g=id=>document.getElementById(id);function filter(){const p=g('product').value,r=g('role').value,s=g('status').value,q=g('q').value.trim().toLowerCase();let n=0;for(const a of document.querySelectorAll('article')){const d=a.dataset;a.hidden=Boolean((p&&d.product!==p)||(r&&d.role!==r)||(s?d.status!==s:['draft','retired'].includes(d.status))||(q&&!a.textContent.toLowerCase().includes(q)));if(!a.hidden)n++;}g('count').textContent=n+' entries';} for(const i of ['q','product','role','status'])g(i).addEventListener('input',filter);filter();
</script></html>'''
target=R/'index.html'
if '--check' in sys.argv: assert target.read_text()==html,'Regenerate gallery'
else: target.write_text(html)
print('Verified',len(rows),'catalog entries and',sum('file' in r for r in rows),'local assets')

