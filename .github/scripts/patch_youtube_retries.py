from pathlib import Path

p = Path('PipePipeClient/app/src/main/java/org/schabi/newpipe/player/PlayerErrorHandler.kt')
s = p.read_text(encoding='utf-8')

if 'maxAttemptsFor' in s:
    print('retry patch already present')
else:
    old = '''    private class Recovery(val itemId: String, val httpStatus: Int?) {
        fun repeatedRejection(status: Int, youtube: Boolean): Type? {
            return if (youtube && httpStatus == 403 && status == 403) Type.ANTI_BOT else null
        }
    }'''
    new = '''    private class Recovery(val itemId: String, val httpStatus: Int?, var attempts: Int = 1)'''
    assert old in s, 'Recovery class missing'
    s = s.replace(old, new, 1)

    old = '''        // Only one automatic recovery is allowed until playback becomes ready again.
        if (recovery?.itemId == item.uuid) {
            pauseAndReport(error)
            return
        }
        clearRecoveryReport()
        recovery = Recovery(item.uuid, httpStatus)'''
    new = '''        // Automatic recovery: up to 3 attempts when the server answers (e.g. a rejected
        // media URL) and up to 5 when the network itself is unstable.
        val maxAttempts = maxAttemptsFor(httpStatus)
        if (recovery?.itemId == item.uuid) {
            val previous = recovery!!
            if (previous.attempts >= maxAttempts) {
                pauseAndReport(error)
                return
            }
            previous.attempts += 1
            chooseClientForAttempt(previous.attempts, httpStatus)
            clearRecoveryReport()
            recovery = Recovery(item.uuid, httpStatus, previous.attempts)
        } else {
            clearRecoveryReport()
            recovery = Recovery(item.uuid, httpStatus, 1)
        }'''
    assert old in s, 'recovery block missing'
    s = s.replace(old, new, 1)

    old = '''        val rejection = if (status != null && item != null && recovery?.itemId == item.uuid) {
            recovery?.repeatedRejection(status, item.serviceId == ServiceList.YouTube.serviceId)
        } else null'''
    new = '''        val rejection: Type? = null'''
    assert old in s, 'rejection block missing'
    s = s.replace(old, new, 1)

    old = '''                recoverWithGracePeriod(failure, status)
                if (!player.exoPlayerIsNull()
                    && player.playQueue?.item?.uuid == recovery?.itemId
                ) {
                    player.simpleExoPlayer.playWhenReady = true
                }'''
    new = '''                recoverWithGracePeriod(failure, status)
                if (!player.exoPlayerIsNull()
                    && player.playQueue?.item?.uuid == recovery?.itemId
                ) {
                    player.simpleExoPlayer.playWhenReady = true
                }'''
    assert old in s, 'status block missing'

    anchor = '''    private fun pauseAndReport(error: PlayerError) {'''
    helpers = '''    private fun maxAttemptsFor(httpStatus: Int?): Int =
        if (httpStatus == null) 5 else 3

    private fun chooseClientForAttempt(attempt: Int, httpStatus: Int?) {
        if (httpStatus != 403 && httpStatus != 429) {
            return
        }
        val client = when {
            attempt <= 1 -> "visionos"
            attempt == 2 -> "tv_samsung"
            else -> "mweb"
        }
        org.schabi.newpipe.extractor.NewPipe.setYoutubePlayerClient(client)
    }

''' + anchor
    assert anchor in s, 'pauseAndReport anchor missing'
    s = s.replace(anchor, helpers, 1)

    p.write_text(s, encoding='utf-8')
    print('retry patch OK')
