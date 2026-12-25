from pathlib import Path
import re

res = Path('PipePipeClient/app/src/main/res')

# ---------- 1) URLs ----------
dnt = res / 'values' / 'donottranslate.xml'
s = dnt.read_text(encoding='utf-8')
s = re.sub(r'(<string name="donation_url">)[^<]*(</string>)',
           r'\g<1>https://mz.at.ua/donate/index.html\g<2>', s)
s = re.sub(r'(<string name="website_url">)[^<]*(</string>)',
           r'\g<1>https://github.com/M-Z-Developer/FreeVids\g<2>', s)
s = re.sub(r'(<string name="privacy_policy_url">)[^<]*(</string>)',
           r'\g<1>https://github.com/M-Z-Developer/FreeVids\g<2>', s)
dnt.write_text(s, encoding='utf-8')
print('urls updated')

# ---------- 2) Update checker from own repo ----------
w = Path('PipePipeClient/app/src/main/java/org/schabi/newpipe/NewVersionWorker.kt')
s = w.read_text(encoding='utf-8')
s = re.sub(r'private const val NEWPIPE_API_URL = "[^"]*"',
           'private const val NEWPIPE_API_URL = "https://api.github.com/repos/M-Z-Developer/FreeVids/releases"', s)
w.write_text(s, encoding='utf-8')
print('update checker url updated')

# ---------- 3) English strings ----------
en = res / 'values' / 'strings.xml'
s = en.read_text(encoding='utf-8')

EN_DESC = ('FreeVids is a light, modified version of the open-source PipePipe app '
           '(a fork of NewPipe) that lets you browse, stream and download videos from '
           'YouTube and supported services, without ads. Features include background '
           'and popup playback, downloads, subscriptions and playlists, SponsorBlock '
           'and DeArrow, PeerTube plugin support, a modern dark theme and a full Arabic interface.')
EN_CONTRIB = ('FreeVids is maintained at https://github.com/M-Z-Developer/FreeVids. '
              'Bug reports, translations, design ideas and code changes are welcome there.')
EN_DONATE = ('Thank you for using FreeVids! FreeVids is a free, open-source app made without ads. '
             'If you find it useful and want to support its development, you can donate here: '
             'https://mz.at.ua/donate/index.html')
EN_NOTICE = ('License notice: FreeVids is an unofficial modified version (fork) of PipePipe '
             '(https://github.com/InfinityLoop1308/PipePipe) and NewPipe '
             '(https://github.com/TeamNewPipe/NewPipe). We do not claim ownership of the '
             'original project, its name or its code. FreeVids is distributed under the GNU '
             'General Public License v3.0, and every original license, attribution and '
             'copyright notice remains with its respective authors. Source code: '
             'https://github.com/InfinityLoop1308/PipePipe and '
             'https://github.com/M-Z-Developer/FreeVids')

def set_string(text, name, value):
    pat = re.compile(r'<string name="' + re.escape(name) + r'"[^>]*>.*?</string>', re.S)
    new = '<string name="%s">%s</string>' % (name, value)
    if pat.search(text):
        return pat.sub(lambda m: new, text, count=1)
    return text.replace('</resources>', '    ' + new + '\n</resources>')

s = set_string(s, 'app_description_new', EN_DESC)
s = set_string(s, 'contribution_encouragement', EN_CONTRIB)
s = set_string(s, 'donation_dialog_message', EN_DONATE)
s = set_string(s, 'license_notice', EN_NOTICE)
s = set_string(s, 'view_on_github', 'View source code on GitHub')
s = set_string(s, 'website_url_label', 'Website')
# license string stays a title; make sure notice exists near it
en.write_text(s, encoding='utf-8')
print('english strings updated')

# ---------- 4) Arabic strings ----------
ar = res / 'values-ar' / 'freevids_strings.xml'
AR_DESC = ('الفيديوهات الحرة هو نسخة معدلة خفيفة من تطبيق PipePipe مفتوح المصدر (المشتق من NewPipe)، '
           'تتيح لك استعراض وتنزيل الفيديوهات من يوتيوب والخدمات المدعومة بدون إعلانات. '
           'المميزات: التشغيل في الخلفية والنافذة المنبثقة، التنزيلات، الاشتراكات وقوائم التشغيل، '
           'SponsorBlock وDeArrow، دعم إضافة PeerTube، وضع مظلم عصري، وواجهة عربية كاملة.')
AR_CONTRIB = ('مستودع الفيديوهات الحرة على https://github.com/M-Z-Developer/FreeVids — '
              'البلاغات والترجمات والأفكار والتعديلات البرمجية مرحّب بها هناك.')
AR_DONATE = ('شكرًا لاستخدامك الفيديوهات الحرة! التطبيق مجاني ومفتوح المصدر وبلا إعلانات. '
             'إذا أعجبك وترغب بدعم تطويره يمكنك التبرع من هنا: https://mz.at.ua/donate/index.html')
AR_NOTICE = ('تنويه الترخيص: الفيديوهات الحرة نسخة معدلة غير رسمية (fork) من تطبيقي PipePipe '
             '(https://github.com/InfinityLoop1308/PipePipe) وNewPipe '
             '(https://github.com/TeamNewPipe/NewPipe)، ولا ندعي ملكية المشروع الأصلي ولا اسمه '
             'ولا كوده. التطبيق موزّع تحت رخصة GNU GPL v3.0، وتبقى جميع التراخيص والحقوق وحقوق '
             'النشر الأصلية لأصحابها. الكود المصدري: https://github.com/InfinityLoop1308/PipePipe '
             'و https://github.com/M-Z-Developer/FreeVids')

block = '''    <string name="app_description_new">%s</string>
    <string name="title_activity_about_new">عن الفيديوهات الحرة</string>
    <string name="tab_about">حول</string>
    <string name="contribution_title">المساهمة</string>
    <string name="contribution_encouragement">%s</string>
    <string name="donation_title">التبرع</string>
    <string name="donation_dialog_message">%s</string>
    <string name="license_notice">%s</string>
    <string name="view_on_github">الكود المصدري على GitHub</string>
''' % (AR_DESC, AR_CONTRIB, AR_DONATE, AR_NOTICE)

if ar.exists():
    s = ar.read_text(encoding='utf-8')
else:
    s = '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n</resources>\n'
# remove existing overrides of these keys to avoid duplicates
for name in ['app_description_new', 'title_activity_about_new', 'tab_about', 'contribution_title',
             'contribution_encouragement', 'donation_title', 'donation_dialog_message',
             'license_notice', 'view_on_github']:
    s = re.sub(r'\s*<string name="' + re.escape(name) + r'"[^>]*>.*?</string>', '', s, flags=re.S)
s = s.replace('</resources>', block + '</resources>')
ar.write_text(s, encoding='utf-8')
print('arabic strings updated')

# ---------- 5) About layout: show license notice ----------
lay = res / 'layout' / 'fragment_about.xml'
s = lay.read_text(encoding='utf-8')
if 'license_notice' not in s:
    tpl = '''
        <org.schabi.newpipe.views.NewPipeTextView
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:paddingTop="10dp"
            android:text="@string/license_notice"
            android:textAppearance="@android:style/TextAppearance.Small" />

'''
    idx = s.rfind('</LinearLayout>')
    if idx == -1:
        raise SystemExit('layout end not found')
    s = s[:idx] + tpl + s[idx:]
    lay.write_text(s, encoding='utf-8')
    print('about layout updated')
else:
    print('about layout already has notice')

# ---------- 6) repository notice file ----------
notice = '''# FreeVids - license and attribution notice

FreeVids is an unofficial modified version (fork) of PipePipe
(https://github.com/InfinityLoop1308/PipePipe), which itself is based on NewPipe
(https://github.com/TeamNewPipe/NewPipe).

We do not claim ownership of the original projects, their names, logos or code.
All original copyright, attribution and license notices remain with their
authors. FreeVids is distributed under the GNU General Public License v3.0,
same as the upstream projects.

Upstream sources:
- https://github.com/InfinityLoop1308/PipePipe
- https://github.com/InfinityLoop1308/PipePipeClient
- https://github.com/InfinityLoop1308/PipePipeExtractor
- https://github.com/TeamNewPipe/NewPipe
- https://github.com/TeamNewPipe/NewPipeExtractor

This fork's changes: https://github.com/M-Z-Developer/FreeVids
Plugins repository: https://github.com/M-Z-Developer/FreeVids-Plugins
Donations: https://mz.at.ua/donate/index.html
'''
Path('NOTICE.md').write_text(notice, encoding='utf-8')
print('NOTICE.md written')
