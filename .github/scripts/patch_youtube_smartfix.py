from pathlib import Path

p = Path('PipePipeExtractor/extractor/src/main/java/org/schabi/newpipe/extractor/services/youtube/extractors/YoutubeStreamExtractor.java')
s = p.read_text(encoding='utf-8')

old = '''        if ((extractionError != null || hasNoExtractedStreams()) && !mwebFallbackUsed) {
            if (tryFallbackClients(videoId)) {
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
        }'''
new = '''        if ((extractionError != null || hasNoExtractedStreams()) && !mwebFallbackUsed) {
            if (tryFallbackClients(videoId)) {
                extractionError = null;
                cachedAudioStreams = new ArrayList<>();
                cachedVideoStreams = new ArrayList<>();
                cachedVideoOnlyStreams = new ArrayList<>();
                try {
                    if (mwebFallbackUsed
                            || "mweb".equals(NewPipe.getYoutubePlayerClient())) {
                        buildSabrStreams(videoId);
                    } else {
                        // TV Samsung fallback returns direct formats
                        extractDirectFormats(videoId);
                    }
                    if (hasNoExtractedStreams() && hasSabrStreamingUrl()) {
                        buildSabrStreams(videoId);
                    }
                } catch (final Exception e) {
                    extractionError = e;
                }
            }
        }'''
assert old in s, 'fallback block missing'
s = s.replace(old, new, 1)
p.write_text(s, encoding='utf-8')
print('smart chain extract fix OK')
