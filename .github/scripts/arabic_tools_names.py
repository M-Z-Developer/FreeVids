from pathlib import Path

p = Path('PipePipeClient/app/src/main/res/values-ar/freevids_strings.xml')
s = p.read_text(encoding='utf-8')

entries = [
    ('sponsor_block', 'SponsorBlock (أداة لحظر الإعلانات والدعايات)'),
    ('sponsor_block_enable_title', 'تفعيل SponsorBlock (أداة لحظر الإعلانات والدعايات)'),
    ('sponsor_block_enable_summary', 'تخطي الإعلانات والدعايات تلقائيًا في الفيديوهات. تعمل مع YouTube وBiliBili.'),
    ('sponsor_block_home_page_summary', 'عرض موقع SponsorBlock الرسمي.'),
    ('sponsor_block_privacy_summary', 'عرض سياسة الخصوصية الخاصة بـSponsorBlock.'),
    ('sponsor_block_privacy_policy_text', 'سياسة خصوصية SponsorBlock'),
    ('settings_category_sponsor_block_categories_title', 'فئات SponsorBlock (أداة لحظر الإعلانات والدعايات)'),
    ('settings_category_sponsor_block_categories_summary', 'اختر أنواع مقاطع الفيديو التي تُتخطى، مع ألوانها على شريط التقدم.'),
    ('sponsor_block_skip_mode_enabled', 'تلقائي'),
    ('sponsor_block_skip_mode_manual', 'يدوي'),
    ('sponsor_block_skip_mode_highlight', 'تمييز فقط'),
    ('sponsor_block_manual_unskip_button', 'إلغاء التخطي'),
    ('sponsor_block_manual_skip_button', 'تخطي'),
    ('sponsor_block_show_manual_skip_title', 'عرض أزرار التخطي اليدوي'),
]

added = []
for key, value in entries:
    if f'name="{key}"' not in s:
        added.append(f'    <string name="{key}">{value}</string>')

if added:
    block = '\n'.join(added) + '\n'
    assert '</resources>' in s
    s = s.replace('</resources>', block + '</resources>', 1)

old_dearrow = '<string name="dearrow_enable_title">تفعيل DeArrow</string>'
new_dearrow = '<string name="dearrow_enable_title">تفعيل DeArrow (أداة لاستبدال العناوين والصور المصغرة)</string>'
if old_dearrow in s:
    s = s.replace(old_dearrow, new_dearrow, 1)

p.write_text(s, encoding='utf-8')
print('arabic tools updated, added', len(added))
