"""Check the project manifest and create a browser bundle."""
import ast
import contextlib
import io
import json
import shutil
from pathlib import Path

out = Path('dist')
shutil.copytree('web',out,dirs_exist_ok=True)
items = json.loads(Path('catalog.json').read_text())
assert len(items)>=336
assert len({v['path'] for v in items}) == len(items)
assert {v['path'] for v in items} == {p.as_posix() for p in Path('projects').rglob('*.py')}
assert len({v['title'] for v in items}) == len(items)
assert len({Path(v['path']).stem for v in items}) == len(items)
seen=set()
for i,v in enumerate(items):
    src=Path(v['path']).read_text()
    tree=ast.parse(src)
    tree.body=tree.body[1:]
    signature=ast.dump(tree)
    assert signature not in seen,v['title']
    seen.add(signature)
    with contextlib.redirect_stdout(io.StringIO()) as stream:
        exec(src,{'input':lambda:v['sample']})
    assert stream.getvalue().strip()==v['expected'],v['title']
    lines = [line for line in src.splitlines() if line.strip() and not line.startswith(('"""','import ','s = input'))]
    v['hint'] = "Trace this line with the sample first — " + next((line.strip() for line in lines if any(k in line for k in ['for ', 'if ', 'while ', 'sum(', 'round('])), lines[-1].strip())[:110]
    steps=len(list(ast.walk(tree)))
    v.update(source=src,level='Beginner' if steps<65 else 'Intermediate' if steps<145 else 'Advanced',minutes=max(5,5*(1+steps//40)))
print(len(items),'distinct programs matched the sample snapshots')
extras={
'InstaAutomation':'Requires an external account. Review only. Never put credentials in source.',
'GPSTrackRoute':'gmplot and route.csv. Use only non-sensitive location data.',
'FaceBookSentimentAnalysis':'pandas, nltk, VADER and a local dataset.',
'PlagrisimChecker':'Tk desktop, nltk and language data.',
'SpeedTest':'speedtest-cli and a network connection.',
'CrowdComputing':'matplotlib and a desktop display.',
'DataCompression':'Pillow and NumPy plus an image file.',
'ImageLibrary':'Pillow and NumPy plus an image file.',
'Networkx':'networkx and matplotlib.',
'TicTacToe':'NumPy and a terminal.'}
originals=[]
for p in sorted(Path('.').glob('*.py')):
    if p.name=='build.py':continue
    note=extras.get(p.stem,'Desktop with Tk / turtle.' if 'turtle' in p.read_text(errors='replace') else 'Python terminal. Inspect prompts and local files first.')
    originals.append(dict(title=p.stem,path=p.name,note=note))
assert len(originals)==26
(out/'data.json').write_text(json.dumps(dict(items=items,originals=originals),ensure_ascii=False))
