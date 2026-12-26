from pathlib import Path

p = Path('PipePipeClient/app/src/main/java/org/schabi/newpipe/player/PlayerErrorHandler.kt')
s = p.read_text(encoding='utf-8')

old = '''            status != null -> {
                if (status == 403 && item != null
                    && item.serviceId == ServiceList.YouTube.serviceId
                ) {
                    // The direct VisionOS URL was rejected; use MWEB/SABR on the auto retry.
                    org.schabi.newpipe.extractor.NewPipe.setYoutubePlayerClient("mweb")
                }
                recoverWithGracePeriod(failure, status)
            }'''
new = '''            status != null -> {
                // A rejected media URL (for example a VisionOS googlevideo link that starts
                // answering 403 mid-playback) is retried with a freshly extracted source and
                // playback resumes by itself, without waiting for the user to press play.
                recoverWithGracePeriod(failure, status)
                if (!player.exoPlayerIsNull()
                    && player.playQueue?.item?.uuid == recovery?.itemId
                ) {
                    player.simpleExoPlayer.playWhenReady = true
                }
            }'''
assert old in s, 'status block missing'
s = s.replace(old, new, 1)
p.write_text(s, encoding='utf-8')
print('status retry patch OK')
