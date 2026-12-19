"""Проверка всех ответов, внутренних ссылок и актуальности index.html."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import unquote
from build import ROOT, render, tasks

items = tasks()
assert [n for task in items for n in task['numbers']] == list(range(1, 28))
for md in ROOT.rglob('*.md'):
    for path in re.findall(r'\]\(([^)]+)\)', md.read_text(encoding='utf-8')):
        if path.startswith(('https://', '#')):
            continue
        target = md.parent / unquote(path.split('#')[0])
        assert target.exists(), (md, path)
assert render() == (ROOT / 'index.html').read_text(encoding='utf-8'), 'Запусти tools/build.py'

with tempfile.TemporaryDirectory() as cwd:
    for task in items:
        for index, name in enumerate(task['code']):
            path = ROOT / 'tasks' / task['id'] / name
            if name == 'turtle_demo.py':
                compile(path.read_text(encoding='utf-8'), name, 'exec')
                continue
            result = subprocess.check_output([sys.executable, str(path)], cwd=cwd,
                                             timeout=90, text=True).strip()
            answers = task['answers']
            if name == '19-21.py':
                expected = '\n'.join(f'{n}: {a}' for n, a in zip(task['numbers'], answers))
            elif name == '21.py':
                expected = answers[-1]
            else:
                expected = answers[index if len(answers) > 1 else 0]
            assert result == expected, (name, result, expected)
            print(name, 'OK')
