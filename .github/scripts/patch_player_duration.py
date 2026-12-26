from pathlib import Path

p = Path('PipePipeClient/app/src/main/java/org/schabi/newpipe/player/PlayerProgressController.kt')
s = p.read_text(encoding='utf-8')

old = '''        onUpdateProgress(
            currentProgress,
            exoPlayer.duration.toInt(),
            exoPlayer.bufferedPercentage
        )'''
new = '''        // Pass the known stream duration (from StreamInfo) to the UI controls, not
        // exoPlayer.duration: fragmented MP4 streams (e.g. PeerTube object storage) report
        // TIME_UNSET/0 there, which hid the total time and disabled the seek bar.
        onUpdateProgress(
            currentProgress,
            duration,
            exoPlayer.bufferedPercentage
        )'''
assert old in s, 'target block missing'
s = s.replace(old, new, 1)
p.write_text(s, encoding='utf-8')
print('duration patch OK')
