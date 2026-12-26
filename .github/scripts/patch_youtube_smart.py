from pathlib import Path

p = Path('PipePipeExtractor/extractor/src/main/java/org/schabi/newpipe/extractor/services/youtube/extractors/YoutubeStreamExtractor.java')
s = p.read_text(encoding='utf-8')

if 'tryFallbackClients' not in s:
    old = '                    checkPlayabilityStatus(\n                            configuredResponse.getObject("playabilityStatus"), videoId);\n                    if (isPlayerResponseNotValid(configuredResponse, videoId)) {'
    new = '''                    try {
                        checkPlayabilityStatus(
                                configuredResponse.getObject("playabilityStatus"), videoId);
                    } catch (final ExtractionException e) {
                        primaryPlayerError = e;
                        return;
                    }
                    if (isPlayerResponseNotValid(configuredResponse, videoId)) {'''
    assert old in s, 'tv playability block missing'
    s = s.replace(old, new, 1)

    s = s.replace('if (tryMwebFallback(videoId))', 'if (tryFallbackClients(videoId))')

    anchor = '''    private CancellableCall fetchMwebJsonPlayer(@Nonnull final ContentCountry contentCountry,'''
    helper = '''    private boolean tryFallbackClients(@Nonnull final String videoId) {
        // Ordered per-video fallback: VisionOS (primary) -> TV Samsung -> MWEB/SABR.
        if (tryConfiguredClientFallback("tv_samsung", videoId)) {
            return true;
        }
        return tryMwebFallback(videoId);
    }

    private boolean tryConfiguredClientFallback(@Nonnull final String client,
                                                @Nonnull final String videoId) {
        try {
            primaryPlayerError = null;
            configuredStreamingData = null;
            final CancellableCall call = fetchConfiguredJsonPlayer(
                    NewPipe.getPreferredContentCountry(),
                    NewPipe.getPreferredLocalization(), videoId, client);
            awaitRequiredCalls(new CancellableCall[]{call},
                    ServiceList.YouTube.getLoadingTimeout());
            if (primaryPlayerError == null && configuredStreamingData != null) {
                return true;
            }
        } catch (final Exception ignored) {
            // Try the next fallback client
        }
        return false;
    }

''' + anchor
    assert anchor in s, 'anchor missing'
    s = s.replace(anchor, helper, 1)
    p.write_text(s, encoding='utf-8')
    print('extractor chain patched')
else:
    print('extractor already patched')

# Remove the YouTube extraction endpoint preference from Advanced settings
x = Path('PipePipeClient/app/src/main/res/xml/advanced_settings.xml')
t = x.read_text(encoding='utf-8')
old = '''        <ListPreference
                android:defaultValue="visionos"
                android:entries="@array/youtube_player_client_entries"
                android:entryValues="@array/youtube_player_client_values"
                android:key="@string/youtube_player_client_key"
                android:summary="%s"
                android:title="@string/youtube_player_client_title"
                app:singleLineTitle="false"
                app:iconSpaceReserved="false" />

'''
if old in t:
    t = t.replace(old, '', 1)
    x.write_text(t, encoding='utf-8')
    print('settings option removed')
else:
    print('settings option already absent')
