"""Check installable skill metadata, local Markdown links and Python syntax offline.

This is a package-integrity check, not an agent behaviour evaluation.
"""
import ast
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def check(root=ROOT):
    errors = []
    for name in ('README.md', 'LICENSE', 'requirements.txt', 'examples/run_demo.py',
                 'docs/idle-preview.png', 'docs/idle-sheet.png'):
        if not (root / name).is_file():
            errors.append(f'Missing {name}')
    skills = sorted((root / 'skills').glob('*/SKILL.md'))
    if not skills:
        errors.append('No skill entrypoints found')
    for path in skills:
        text = path.read_text(encoding='utf-8')
        match = re.match(r'\A---\n(.*?)\n---\n', text, re.S)
        if not match:
            errors.append(f'{path.relative_to(root)}: missing frontmatter')
            continue
        front = match.group(1)
        name = re.search(r'^name: ([a-z0-9-]{1,64})$', front, re.M)
        description = re.search(r'^description: (.+)$', front, re.M)
        if not name or name.group(1) != path.parent.name:
            errors.append(f'{path.relative_to(root)}: name must match its folder')
        if not description:
            errors.append(f'{path.relative_to(root)}: missing description')
        if not (path.parent / 'LICENSE').is_file():
            errors.append(f'{path.relative_to(root)}: missing portable licence')
    for path in root.rglob('*'):
        if any(part in {'.git', '.venv', 'work', '__pycache__'} for part in path.relative_to(root).parts):
            continue
        if path.suffix == '.py':
            try:
                ast.parse(path.read_text(encoding='utf-8'), filename=str(path))
            except SyntaxError as error:
                errors.append(str(error))
        if path.suffix != '.md':
            continue
        text = re.sub(r'```.*?```', '', path.read_text(encoding='utf-8'), flags=re.S)
        for target in re.findall(r'\]\(([^)]+)\)', text):
            if '://' in target or target.startswith(('#', 'mailto:')):
                continue
            target = target.split('#', 1)[0]
            if target and not (path.parent / target).exists():
                errors.append(f'{path.relative_to(root)}: broken local link {target}')
    return skills, errors


if __name__ == '__main__':
    skills, errors = check()
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'{len(skills)} skill packages checked; local file links and Python syntax pass. No behavioural acceptance inferred.')
