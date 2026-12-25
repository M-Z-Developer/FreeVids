from pathlib import Path
import re

res = Path('PipePipeClient/app/src/main/res')

def set_string(text, name, value):
    pat = re.compile(r'<string name="' + re.escape(name) + r'"[^>]*>.*?</string>', re.S)
    new = '<string name="%s">%s</string>' % (name, value)
    if pat.search(text):
        return pat.sub(lambda m: new, text, count=1)
    return text.replace('</resources>', '    ' + new + '\n</resources>')

# ---------- 1) dedupe values-ar ----------
ar_strings = res / 'values-ar' / 'strings.xml'
ar_free = res / 'values-ar' / 'freevids_strings.xml'
s_main = ar_strings.read_text(encoding='utf-8')
ar_keys = set(re.findall(r'<(?:string|plurals|string-array) name="([^"]+)"', s_main))

s_free = ar_free.read_text(encoding='utf-8')
removed = 0
for name in list(ar_keys):
    pat = re.compile(r'\s*<(?:string|plurals|string-array) name="' + re.escape(name) + r'"[^>]*>.*?</(?:string|plurals|string-array)>', re.S)
    s_free, n = pat.subn('', s_free)
    removed += n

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

s_main = set_string(s_main, 'app_description_new', AR_DESC)
s_main = set_string(s_main, 'title_activity_about_new', 'عن الفيديوهات الحرة')
s_main = set_string(s_main, 'tab_about', 'حول')
s_main = set_string(s_main, 'contribution_title', 'المساهمة')
s_main = set_string(s_main, 'contribution_encouragement', AR_CONTRIB)
s_main = set_string(s_main, 'donation_title', 'التبرع')
s_main = set_string(s_main, 'donation_dialog_message', AR_DONATE)
s_main = set_string(s_main, 'view_on_github', 'الكود المصدري على GitHub')
s_main = set_string(s_main, 'license_notice', AR_NOTICE)
s_main = set_string(s_main, 'proxy_token_summary', 'الصق رمز البروكسي هنا إن كان لديك واحد.')
s_main = set_string(s_main, 'subscription_kofi_title', 'ادعم الفيديوهات الحرة')
ar_strings.write_text(s_main, encoding='utf-8')

# ensure license_notice present in freevids_strings too (not duplicated now)
if 'license_notice' not in re.findall(r'<(?:string|plurals|string-array) name="([^"]+)"', s_free):
    pass
ar_free.write_text(s_free, encoding='utf-8')
print('deduped arabic keys:', removed)

# ---------- 2) English proxy strings ----------
en = res / 'values' / 'strings.xml'
t = en.read_text(encoding='utf-8')
t = set_string(t, 'proxy_token_summary', 'Paste your proxy token here if you have one.')
t = set_string(t, 'subscription_kofi_title', 'Support FreeVids')
t = set_string(t, 'plugins_add_awesome_repository', 'Add community plugin repository')
en.write_text(t, encoding='utf-8')

# ---------- 3) app icon drawable used by splash and notifications ----------
icon = res / 'drawable' / 'ic_pipepipe.xml'
icon.write_text('''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path
        android:fillColor="#4371AD"
        android:pathData="M24,0 L84,0 A24,24 0 0 1 108,24 L108,84 A24,24 0 0 1 84,108 L24,108 A24,24 0 0 1 0,84 L0,24 A24,24 0 0 1 24,0 Z" />
    <path
        android:fillColor="#00000000"
        android:strokeColor="#FFFFFF"
        android:strokeWidth="7"
        android:strokeLineJoin="round"
        android:pathData="M34,25 L34,83 L79,54 Z" />
</vector>
''', encoding='utf-8')
print('icon drawable replaced')

# ---------- 4) error reporting targets ----------
err = Path('PipePipeClient/app/src/main/java/org/schabi/newpipe/error/ErrorActivity.java')
t = err.read_text(encoding='utf-8')
t = t.replace('feedback@pipepipe.dev', 'mozayd113@gmail.com')
t = t.replace('https://github.com/InfinityLoop1308/PipePipe/issues',
              'https://github.com/M-Z-Developer/FreeVids/issues')
err.write_text(t, encoding='utf-8')

em = Path('PipePipeClient/app/src/main/java/org/schabi/newpipe/util/ErrorMatcher.java')
t = em.read_text(encoding='utf-8')
t = t.replace('https://github.com/InfinityLoop1308/PipePipe/wiki/FAQ',
              'https://github.com/M-Z-Developer/FreeVids/issues')
em.write_text(t, encoding='utf-8')

# ---------- 5) announcement source ----------
ma = Path('PipePipeClient/app/src/main/java/org/schabi/newpipe/MainActivity.java')
t = ma.read_text(encoding='utf-8')
t = t.replace('https://github.com/InfinityLoop1308/PipePipe/wiki/Announcement',
              'https://raw.githubusercontent.com/M-Z-Developer/FreeVids/main/.github/announcement.txt')
ma.write_text(t, encoding='utf-8')
Path('.github/announcement.txt').write_text('\n', encoding='utf-8')
print('error/announcement targets updated')
