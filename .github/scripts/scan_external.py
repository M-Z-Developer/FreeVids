from pathlib import Path
import re

roots = [Path('PipePipeClient/app/src/main/res'), Path('PipePipeClient/app/src/main/java')]
pat = re.compile(r'(newpipe\.net|ko-fi|InfinityLoop1308|TeamNewPipe|PipePipe|pipepipe)', re.I)

hits = []
for root in roots:
    for f in root.rglob('*'):
        if f.is_dir() or f.suffix not in ('.xml', '.kt', '.java'):
            continue
        if '/values-' in str(f) and '/values-ar' not in str(f):
            continue
        try:
            text = f.read_text(encoding='utf-8', errors='ignore')
        except Exception:
            continue
        for i, line in enumerate(text.splitlines(), 1):
            if pat.search(line):
                hits.append(f'{f}:{i}: {line.strip()[:180]}')

print('TOTAL', len(hits))
for h in hits[:250]:
    print(h)
