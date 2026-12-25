from pathlib import Path
import re, struct

res = Path('PipePipeClient/app/src/main/res')
print('IC_FILES')
for f in res.rglob('*ic_pipepipe*'):
    extra = ''
    if f.suffix == '.png':
        try:
            d = f.read_bytes()
            w, h = struct.unpack('>II', d[16:24])
            extra = f' {w}x{h}'
        except Exception:
            pass
    print(f, f.stat().st_size, extra)

print('DUPES_AR')
keys = {}
for f in (res / 'values-ar').glob('*.xml'):
    try:
        t = f.read_text(encoding='utf-8')
    except Exception:
        continue
    for m in re.finditer(r'<(string|plurals|string-array) name="([^"]+)"', t):
        keys.setdefault(m.group(2), []).append(f.name)
for k, v in keys.items():
    if len(v) > 1:
        print(k, v)

print('ANNOUNCE')
f = Path('PipePipeClient/app/src/main/java/org/schabi/newpipe/MainActivity.java')
for i, line in enumerate(f.read_text(encoding='utf-8').splitlines(), 1):
    if 'Announcement' in line or 'getAsync' in line:
        print(i, line.strip()[:200])
