import re
from pathlib import Path

base = Path('PipePipeClient/app/src/main/res/values-ar/strings.xml')
free = Path('PipePipeClient/app/src/main/res/values-ar/freevids_strings.xml')

base_text = base.read_text(encoding='utf-8')
base_keys = set(re.findall(r'<string\s+name="([^"]+)"', base_text))

lines = free.read_text(encoding='utf-8').splitlines()
out = []
removed = 0
for line in lines:
    m = re.match(r'\s*<string\s+name="([^"]+)"', line)
    if m and m.group(1) in base_keys:
        removed += 1
        continue
    out.append(line)
free.write_text('\n'.join(out) + '\n', encoding='utf-8')

repls = {
    'channel_tab_shorts': 'المقاطع القصيرة',
    'channel_tab_info': 'المعلومات',
    'sponsor_block': 'SponsorBlock (أداة لحظر الإعلانات والدعايات)',
    'sponsor_block_enable_title': 'تفعيل SponsorBlock (أداة لحظر الإعلانات والدعايات)',
}
for key, val in repls.items():
    base_text = re.sub(
        r'(<string\s+name="' + re.escape(key) + r'">).*?(</string>)',
        lambda m: m.group(1) + val + m.group(2),
        base_text, count=1)

if '<string name="sponsor_block_enable_summary">' in base_text:
    base_text = re.sub(
        r'<string\s+name="sponsor_block_enable_summary">.*?</string>',
        '<string name="sponsor_block_enable_summary">تخطي الإعلانات والدعايات تلقائيًا في الفيديوهات. تعمل مع YouTube وBiliBili.</string>',
        base_text, count=1)

base.write_text(base_text, encoding='utf-8')
print('removed duplicates:', removed)
