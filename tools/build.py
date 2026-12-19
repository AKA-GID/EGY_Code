"""Сборка автономного справочника из файлов в tasks/."""
from html import escape
from pathlib import Path
import io
import json
import keyword
import re
import tokenize

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / 'tools'


def highlight(source):
    """Раскрашиваем код один раз при сборке, сохраняя исходные пробелы."""
    lines = source.splitlines(keepends=True)
    offsets = [0]
    for line in lines:
        offsets.append(offsets[-1] + len(line))
    result = []
    pos = 0
    for tok in tokenize.generate_tokens(io.StringIO(source).readline):
        color = {tokenize.COMMENT: 'cm', tokenize.STRING: 'str',
                 tokenize.NUMBER: 'num'}.get(tok.type)
        if keyword.iskeyword(tok.string):
            color = 'kw'
        if not color:
            continue
        row, col = tok.start
        start = offsets[row - 1] + col
        result.append(escape(source[pos:start]))
        result.append(f'<span class="{color}">{escape(tok.string)}</span>')
        pos = start + len(tok.string)
    return ''.join(result) + escape(source[pos:])


def read_task(folder):
    md = (folder / 'README.md').read_text(encoding='utf-8')
    title, intro = md.split('\n\n')[1:3]
    pages = re.search(r'стр\. ([0-9–]+)', md)[1]
    number = folder.name
    first, last = map(int, (number.split('-')[0], number.split('-')[-1]))
    answers = re.findall(r'```text\n(.*?)\n```', md, flags=re.S)
    code = {p.name: highlight(p.read_text(encoding='utf-8').rstrip())
            for p in sorted(folder.glob('*.py'))}
    notes = {p.name: p.read_text(encoding='utf-8') for p in sorted(folder.glob('notes*.txt'))}
    files = sorted(p.name for p in folder.iterdir() if p.name.startswith('demo_') or p.suffix == '.tsv')
    return dict(id=number, numbers=list(range(first, last + 1)), title=title.split(' · ')[1],
                intro=intro, page=(int(pages.split('–')[0])+1)//2, pages=pages,
                idea=md.split('## Как решить\n\n')[1].split('\n\n##')[0],
                edit=md.split('## Что менять\n\n')[1].split('\n\n##')[0],
                answers=answers, code=code, notes=notes, files=files)


def tasks():
    return [read_task(p.parent) for p in sorted((ROOT / 'tasks').glob('*/README.md'))]


def render():
    data = dict(pdf=next(ROOT.glob('*.pdf')).name, tasks=tasks())
    template = (TOOLS / 'template.html').read_text(encoding='utf-8')
    encoded = json.dumps(data, ensure_ascii=False).replace('<', r'\u003c')
    return template.replace('/*DATA*/', encoded)


if __name__ == '__main__':
    (ROOT / 'index.html').write_text(render(), encoding='utf-8')
