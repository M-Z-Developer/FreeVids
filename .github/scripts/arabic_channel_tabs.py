from pathlib import Path

p = Path('PipePipeClient/app/src/main/res/values-ar/freevids_strings.xml')
s = p.read_text(encoding='utf-8')

entries = [
    ('videos_string', 'فيديوهات'),
    ('video', 'فيديو'),
    ('channel_tab_livestreams', 'البث المباشر'),
    ('channel_tab_shorts', 'المقاطع القصيرة'),
    ('channel_tab_playlists', 'قوائم التشغيل'),
    ('channel_tab_channels', 'القنوات'),
    ('channel_tab_albums', 'الألبومات'),
    ('channel_tab_info', 'المعلومات'),
    ('channel_tab_podcasts', 'البودكاست'),
    ('show_channel_tabs', 'تبويبات القناة'),
    ('show_channel_tabs_summary', 'التبويبات المعروضة في صفحات القنوات'),
    ('filter_shorts_title', 'فلترة المقاطع القصيرة'),
]

added = []
for key, value in entries:
    if f'name="{key}"' not in s:
        added.append(f'    <string name="{key}">{value}</string>')

if added:
    block = '\n'.join(added) + '\n'
    assert '</resources>' in s
    s = s.replace('</resources>', block + '</resources>', 1)
    p.write_text(s, encoding='utf-8')
    print('added:', len(added))
else:
    print('nothing to add')
