package org.schabi.newpipe.extractor;

import org.junit.jupiter.api.Test;
import org.schabi.newpipe.extractor.downloader.*;
import org.schabi.newpipe.extractor.exceptions.ExtractionException;
import org.schabi.newpipe.extractor.stream.*;
import org.schabi.newpipe.extractor.channel.ChannelInfo;

import okhttp3.*;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.util.*;

class YoutubeProbeTest {
    static class SimpleDownloader extends Downloader {
        final OkHttpClient client = new OkHttpClient.Builder().followRedirects(true).build();

        private okhttp3.Request toOk(Request req) {
            okhttp3.Request.Builder b = new okhttp3.Request.Builder().url(req.url());
            if (req.headers() != null) {
                for (Map.Entry<String, List<String>> e : req.headers().entrySet()) {
                    if (e.getKey() != null && e.getValue() != null) {
                        b.header(e.getKey(), String.join(", ", e.getValue()));
                    }
                }
            }
            if (req.dataToSend() != null) {
                b.method(req.httpMethod(), RequestBody.create(req.dataToSend(), MediaType.parse("application/json")));
            } else {
                b.method(req.httpMethod(), null);
            }
            return b.build();
        }

        @Override
        public Response execute(Request req) throws IOException {
            try (okhttp3.Response r = client.newCall(toOk(req)).execute()) {
                byte[] raw = r.body() == null ? new byte[0] : r.body().bytes();
                return new Response(r.code(), r.message(), r.headers().toMultimap(),
                        new String(raw, StandardCharsets.UTF_8), raw, r.request().url().toString());
            }
        }

        @Override
        public CancellableCall executeAsync(Request req, AsyncCallback callback) throws IOException {
            Call call = client.newCall(toOk(req));
            CancellableCall cc = new CancellableCall(call);
            call.enqueue(new Callback() {
                @Override public void onFailure(Call c, IOException e) { callback.onError(e); cc.setFinished(); }
                @Override public void onResponse(Call c, okhttp3.Response r) {
                    try (r) {
                        byte[] raw = r.body() == null ? new byte[0] : r.body().bytes();
                        callback.onSuccess(new Response(r.code(), r.message(), r.headers().toMultimap(),
                                new String(raw, StandardCharsets.UTF_8), raw, r.request().url().toString()));
                    } catch (Exception e) {
                        callback.onError(e);
                    } finally { cc.setFinished(); }
                }
            });
            return cc;
        }
    }

    @Test
    void probeVideo() throws Exception {
        NewPipe.init(new SimpleDownloader());
        String url = "https://www.youtube.com/watch?v=XEzSRgTsTU8";
        for (String client : new String[]{"visionos", "tv_samsung", "mweb"}) {
            NewPipe.setYoutubePlayerClient(client);
            System.out.println("=== PROBE CLIENT " + client);
            try {
                StreamExtractor ex = NewPipe.getService(0).getStreamExtractor(url);
                ex.fetchPage();
                System.out.println("title=" + ex.getName() + " type=" + ex.getStreamType() + " duration=" + ex.getLength());
                System.out.println("videoStreams=" + ex.getVideoStreams().size() + " videoOnly=" + ex.getVideoOnlyStreams().size() + " audio=" + ex.getAudioStreams().size());
                for (VideoStream s : ex.getVideoStreams()) {
                    System.out.println("muxed " + s.getResolution() + " " + s.getContent().substring(0, Math.min(120, s.getContent().length())));
                }
                for (AudioStream s : ex.getAudioStreams()) {
                    System.out.println("audio " + s.getAverageBitrate() + " " + s.getContent().substring(0, Math.min(120, s.getContent().length())));
                }
            } catch (Throwable t) {
                System.out.println("FAILED " + t.getClass().getName() + ": " + t.getMessage());
                t.printStackTrace(System.out);
            }
        }
    }
}
