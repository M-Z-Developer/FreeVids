<div align="center">

<img src="PipePipeClient/app/src/main/res/mipmap-xxxhdpi/ic_launcher.png" width="120" alt="FreeVids icon">

# الفيديوهات الحرة — FreeVids

**نسخة معدلة خفيفة من PipePipe (المشتقة من NewPipe) لمشاهدة وتحميل الفيديوهات بدون إعلانات**

</div>

## عن التطبيق

الفيديوهات الحرة (FreeVids) تطبيق أندرويد مجاني ومفتوح المصدر يتيح لك استعراض وتشغيل وتنزيل الفيديوهات من يوتيوب والخدمات المدعومة بدون إعلانات. التطبيق نسخة معدلة (fork) غير رسمية من [PipePipe](https://github.com/InfinityLoop1308/PipePipe) المبنية على [NewPipe](https://github.com/TeamNewPipe/NewPipe)، مع واجهة عربية كاملة وتعديلات خاصة به.

## المميزات

- تشغيل الفيديو في الخلفية وفي نافذة منبثقة
- تنزيل الفيديو والصوت بعدة جودات
- الاشتراكات وقوائم التشغيل والتاريخ
- دعم SponsorBlock و DeArrow
- دعم إضافة PeerTube مع إضافة ميون https://meyon.com.ye
- وضع مظلم عصري وألوان مخصصة لكل خدمة
- واجهة عربية كاملة، واسم التطبيق «الفيديوهات الحرة»
- إضافات قابلة للتثبيت من مستودع [FreeVids Plugins](https://github.com/M-Z-Developer/FreeVids-Plugins)
- فحص التحديثات من مستودع الإصدارات الخاص بهذا المستودع

## التحميل

نزّل أحدث نسخة من صفحة الإصدارات: [Releases](../../releases)

## الإضافات

إضافات الخدمات (PeerTube, SoundCloud, Bandcamp, media.ccc.de) تُبنى وتُنشر من:
https://github.com/M-Z-Developer/FreeVids-Plugins

## الدعم والتبرع

التطبيق مجاني وبلا إعلانات. لدعم تطويره: https://mz.at.ua/donate/index.html

## الترخيص وتنبيه الملكية

هذا التطبيق **نسخة معدلة غير رسمية (fork)** من PipePipe و NewPipe، ولا ندعي ملكية المشروع الأصلي ولا اسمه ولا كوده. جميع حقوق النشر والتراخيص الأصلية تبقى لأصحابها.

- التطبيق موزّع تحت رخصة [GNU General Public License v3.0](LICENSE).
- المصادر الأصلية:
  - https://github.com/InfinityLoop1308/PipePipe
  - https://github.com/TeamNewPipe/NewPipe
- تفاصيل إضافية في [NOTICE.md](NOTICE.md)

## English

FreeVids is a light, unofficial modified fork of PipePipe (based on NewPipe) for Android: an ad-free way to browse, stream and download videos from YouTube and supported services. It includes background and popup playback, downloads, subscriptions, playlists, SponsorBlock, DeArrow, PeerTube plugin support, a modern dark theme and a full Arabic interface.

This project is not affiliated with or endorsed by the PipePipe or NewPipe projects, and claims no ownership of their names or code. It is distributed under the GNU General Public License v3.0; all original notices remain with their authors. See [NOTICE.md](NOTICE.md).

Donations: https://mz.at.ua/donate/index.html

## بناء التطبيق

المشروع في `PipePipeClient` مع `PipePipeExtractor`، ويُبنى عبر GitHub Actions (ملف `.github/workflows/build-apk.yml`).
