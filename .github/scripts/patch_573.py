import re
from pathlib import Path

root = Path('.')

# 1) Channel tabs: use translated string resources instead of hardcoded English
p = root / 'PipePipeClient/app/src/main/java/org/schabi/newpipe/fragments/list/channel/ChannelFragment.java'
s = p.read_text(encoding='utf-8')
s = s.replace('ChannelVideosFragment.getInstance(currentInfo), "Videos");',
              'ChannelVideosFragment.getInstance(currentInfo), getString(R.string.videos_string));')
s = s.replace('ChannelInfoFragment.getInstance(currentInfo), "Info");',
              'ChannelInfoFragment.getInstance(currentInfo), getString(R.string.channel_tab_info));')
p.write_text(s, encoding='utf-8')

# 2) PeerTube fragmented MP4 seeking: clamp using StreamInfo duration when ExoPlayer reports 0/TIME_UNSET
p = root / 'PipePipeClient/app/src/main/java/org/schabi/newpipe/player/PlayerTransportController.kt'
s = p.read_text(encoding='utf-8')
old = '''        // prevent invalid positions when fast-forwarding/-rewinding
        var normalizedPositionMillis = positionMillis
        if (normalizedPositionMillis < 0) {
            normalizedPositionMillis = 0
        } else if (normalizedPositionMillis > player.simpleExoPlayer.duration) {
            normalizedPositionMillis = player.simpleExoPlayer.duration
        }

        player.simpleExoPlayer.seekTo(normalizedPositionMillis)'''
new = '''        // prevent invalid positions when fast-forwarding/-rewinding
        // fragmented MP4 streams (PeerTube/S3) report TIME_UNSET/0 from ExoPlayer, so use
        // the known StreamInfo duration as the clamp when ExoPlayer's duration is unknown
        val exoDuration = player.simpleExoPlayer.duration
        val itemDurationMillis = (player.currentItem?.duration ?: 0L) * 1000L
        val maxDurationMillis = when {
            exoDuration > 0 && itemDurationMillis > 0 -> minOf(exoDuration, itemDurationMillis)
            exoDuration > 0 -> exoDuration
            itemDurationMillis > 0 -> itemDurationMillis
            else -> Long.MAX_VALUE
        }
        var normalizedPositionMillis = positionMillis
        if (normalizedPositionMillis < 0) {
            normalizedPositionMillis = 0
        } else if (normalizedPositionMillis > maxDurationMillis && maxDurationMillis != Long.MAX_VALUE) {
            normalizedPositionMillis = maxDurationMillis
        }

        player.simpleExoPlayer.seekTo(normalizedPositionMillis)'''
if old not in s:
    raise SystemExit('seekTo block not found')
s = s.replace(old, new, 1)
p.write_text(s, encoding='utf-8')

# 3) YouTube: use TV first on 403 recovery and add final Android Reel fallback
p = root / 'PipePipeClient/app/src/main/java/org/schabi/newpipe/player/PlayerErrorHandler.kt'
s = p.read_text(encoding='utf-8')
s = s.replace('''        } else {
            clearRecoveryReport()
            recovery = Recovery(item.uuid, httpStatus, 1)
        }''', '''        } else {
            clearRecoveryReport()
            recovery = Recovery(item.uuid, httpStatus, 1)
            chooseClientForAttempt(1, httpStatus)
        }''', 1)
s = s.replace('''        val client = when {
            attempt <= 1 -> "visionos"
            attempt == 2 -> "tv_samsung"
            else -> "mweb"
        }''', '''        val client = when {
            attempt <= 1 -> "tv_samsung"
            attempt == 2 -> "mweb"
            else -> "visionos"
        }''', 1)
p.write_text(s, encoding='utf-8')

p = root / 'PipePipeExtractor/extractor/src/main/java/org/schabi/newpipe/extractor/services/youtube/extractors/YoutubeStreamExtractor.java'
s = p.read_text(encoding='utf-8')
marker = '''        if (hasNoExtractedStreams()) {
            if (extractionError == null) {
                throw new ParsingException("Could not get streams");'''
insert = '''        // FreeVids: last resort: Android client muxed formats (often bypasses blocks that
        // affect VisionOS/TV/MWEB for individual videos).
        if ((extractionError != null || hasNoExtractedStreams())
                && androidReelFormats != null && !androidReelFormats.isEmpty()) {
            try {
                cachedAudioStreams = new ArrayList<>();
                cachedVideoStreams = new ArrayList<>();
                cachedVideoOnlyStreams = new ArrayList<>();
                extractAndroidReelMuxedFormats(videoId);
                if (!hasNoExtractedStreams()) {
                    extractionError = null;
                }
            } catch (final Exception ignored) {
            }
        }
''' + marker
if marker not in s:
    raise SystemExit('streams marker not found')
s = s.replace(marker, insert, 1)
p.write_text(s, encoding='utf-8')

# 4) bump version to 5.7.3 (versionCode 1120)
p = root / 'PipePipeClient/app/build.gradle'
s = p.read_text(encoding='utf-8')
s = re.sub(r'def baseVersionCode\s*=\s*\d+', 'def baseVersionCode = 1120', s, count=1)
s = re.sub(r'def appVersionName\s*=\s*"[^"]+"', 'def appVersionName = "5.7.3"', s, count=1)
p.write_text(s, encoding='utf-8')
print('patched 5.7.3 fixes')
