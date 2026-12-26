from pathlib import Path

root = Path('PipePipeExtractor/extractor/src/main/java/org/schabi/newpipe/extractor/services/youtube/extractors')
p = root / 'YoutubeStreamExtractor.java'
s = p.read_text(encoding='utf-8')

if 'tryMwebFallback' in s:
    print('extractor already patched')
else:
    old = '    private String mwebHlsManifestUrl = EMPTY_STRING;'
    new = old + '\n    private boolean mwebFallbackUsed;'
    assert old in s, 'field anchor missing'
    s = s.replace(old, new, 1)

    old = '''            final boolean useSabr = "mweb".equals(selectedClient)
                    && streamType != StreamType.LIVE_STREAM
                    && hasSabrStreamingUrl();'''
    new = '''            final boolean useSabr = ("mweb".equals(selectedClient) || mwebFallbackUsed)
                    && streamType != StreamType.LIVE_STREAM
                    && hasSabrStreamingUrl();'''
    assert old in s, 'useSabr block missing'
    s = s.replace(old, new, 1)

    old = '''        throwIfErrors();
        if (playerResponse == null) {
            throw new ExtractionException("YouTube player response is missing");
        }
        if (primaryPlayerError == null) {
            checkPlayabilityStatus(playerResponse.getObject("playabilityStatus"), videoId);
        }'''
    new = '''        throwIfErrors();
        if (playerResponse == null) {
            throw new ExtractionException("YouTube player response is missing");
        }
        // FreeVids: if the primary client (VisionOS) is refused for this video or returned no
        // streaming data, retry this one video with MWEB/SABR automatically.
        if (primaryPlayerError != null
                || (configuredStreamingData == null && mwebStreamingData == null)) {
            final ExtractionException primary = primaryPlayerError;
            if (tryMwebFallback(videoId)) {
                primaryPlayerError = null;
            } else if (primary != null) {
                throw primary;
            }
        }
        if (primaryPlayerError == null) {
            checkPlayabilityStatus(playerResponse.getObject("playabilityStatus"), videoId);
        }'''
    assert old in s, 'onFetchPage block missing'
    s = s.replace(old, new, 1)

    old = '''        if (hasNoExtractedStreams()) {
            if (extractionError == null) {
                throw new ParsingException("Could not get streams");
            }
            throw propagateFailure(extractionError);
        }'''
    new = '''        // FreeVids: direct streams (VisionOS) may be refused at the CDN after a few seconds or
        // be missing entirely; retry with MWEB/SABR for this video.
        if ((extractionError != null || hasNoExtractedStreams()) && !mwebFallbackUsed) {
            if (tryMwebFallback(videoId)) {
                extractionError = null;
                cachedAudioStreams = new ArrayList<>();
                cachedVideoStreams = new ArrayList<>();
                cachedVideoOnlyStreams = new ArrayList<>();
                try {
                    buildSabrStreams(videoId);
                } catch (final Exception e) {
                    extractionError = e;
                }
            }
        }
        if (hasNoExtractedStreams()) {
            if (extractionError == null) {
                throw new ParsingException("Could not get streams");
            }
            throw propagateFailure(extractionError);
        }'''
    assert old in s, 'ensureStreams block missing'
    s = s.replace(old, new, 1)

    anchor = '''    private CancellableCall fetchMwebJsonPlayer(@Nonnull final ContentCountry contentCountry,'''
    helper = '''    private boolean tryMwebFallback(@Nonnull final String videoId) {
        try {
            final CancellableCall call = fetchMwebJsonPlayer(
                    NewPipe.getPreferredContentCountry(),
                    NewPipe.getPreferredLocalization(), videoId);
            awaitRequiredCalls(new CancellableCall[]{call},
                    ServiceList.YouTube.getLoadingTimeout());
            if (mwebStreamingData != null) {
                mwebFallbackUsed = true;
                return true;
            }
        } catch (final Exception ignored) {
            // Fallback failed; the original error is reported by the caller
        }
        return false;
    }

''' + anchor
    assert anchor in s, 'fetchMweb anchor missing'
    s = s.replace(anchor, helper, 1)
    p.write_text(s, encoding='utf-8')
    print('extractor patched')

# PlayerErrorHandler: on a 403 mid-playback (e.g. VisionOS URL rejected at 0:59), switch to
# MWEB/SABR before the automatic retry so the user does not have to press play again.
eh = Path('PipePipeClient/app/src/main/java/org/schabi/newpipe/player/PlayerErrorHandler.kt')
t = eh.read_text(encoding='utf-8')
old = '            status != null -> recoverWithGracePeriod(failure, status)'
new = '''            status != null -> {
                if (status == 403 && item != null
                    && item.serviceId == ServiceList.YouTube.serviceId
                ) {
                    // The direct VisionOS URL was rejected; use MWEB/SABR on the auto retry.
                    org.schabi.newpipe.extractor.NewPipe.setYoutubePlayerClient("mweb")
                }
                recoverWithGracePeriod(failure, status)
            }'''
if 'setYoutubePlayerClient("mweb")' not in t:
    assert old in t, 'error handler anchor missing'
    t = t.replace(old, new, 1)
    eh.write_text(t, encoding='utf-8')
    print('error handler patched')
else:
    print('error handler already patched')
