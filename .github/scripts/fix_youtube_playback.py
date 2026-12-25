from pathlib import Path

root = Path('PipePipeClient/app/src/main/java/org/schabi/newpipe')

# 1) App.java: always use the direct-URL VisionOS client (no mweb/SABR path)
app = root / 'App.java'
s = app.read_text(encoding='utf-8')
old = '''        final String playerClientKey = context.getString(R.string.youtube_player_client_key);
        final boolean loggedIn = !TextUtils.isEmpty(prefs.getString(
                context.getString(R.string.youtube_cookies_key), null));
        final String defaultClient = loggedIn ? "mweb" : "visionos";
        final String selectedClient = prefs.getString(playerClientKey, defaultClient);
        final boolean allowed = loggedIn
                ? "mweb".equals(selectedClient)
                : "mweb".equals(selectedClient)
                        || "visionos".equals(selectedClient)
                        || "tv_samsung".equals(selectedClient);
        final String reconciledClient = allowed ? selectedClient : defaultClient;
'''
new = '''        final String playerClientKey = context.getString(R.string.youtube_player_client_key);
        // FreeVids: always use the direct-URL VisionOS client. The mweb/SABR client made some
        // videos never start and others freeze after about a minute.
        final String reconciledClient = "visionos";
'''
assert old in s, 'App.java block not found'
s = s.replace(old, new, 1)
app.write_text(s, encoding='utf-8')

# 2) FreeVidsBootstrap: migrate existing installs to drop saved SABR client choice
bs = root / 'FreeVidsBootstrap.java'
b = bs.read_text(encoding='utf-8')
b = b.replace('private static final String DONE_KEY = "import_done_v1";',
              'private static final String DONE_KEY = "import_done_v2";')
marker = '''            // 3) PeerTube instance list fallback, only when absent'''
insert = '''            // 2.5) FreeVids: drop a saved SABR/mweb YouTube client choice so playback uses the
            // reliable direct-URL client
            prefs.edit()
                    .remove("youtube_player_client_key")
                    .remove("youtube_player_client")
                    .remove("youtube_player_client_value")
                    .apply();

'''
assert marker in b, 'bootstrap marker not found'
if 'drop a saved SABR/mweb' not in b:
    b = b.replace(marker, insert + marker, 1)
bs.write_text(b, encoding='utf-8')

# 3) PlayerDataSource: bypass ExoPlayer disk cache for streaming (stale partial cache froze playback)
pds = root / 'player/helper/PlayerDataSource.kt'
p = pds.read_text(encoding='utf-8')
p = p.replace('''    private fun source(headers: Map<String, String>, cache: Boolean): DataSource.Factory =
        httpFactory(headers).let { if (cache) cached(it) else cacheless(it) }''',
'''    private fun source(headers: Map<String, String>, cache: Boolean): DataSource.Factory =
        // FreeVids: never wrap streaming in the on-disk ExoPlayer cache. Reusing a partial cached
        // chunk made videos freeze at the cached position until app data was cleared.
        httpFactory(headers).let { cacheless(it) }''')
p = p.replace('dashFactory(cached(youtubeHttpFactory(rangeParameter = true, rnParameter = true)))',
              'dashFactory(cacheless(youtubeHttpFactory(rangeParameter = true, rnParameter = true)))')
p = p.replace('''        HlsMediaSource.Factory(
            cached(youtubeHttpFactory(rangeParameter = false, rnParameter = false))
        )''',
'''        HlsMediaSource.Factory(
            cacheless(youtubeHttpFactory(rangeParameter = false, rnParameter = false))
        )''')
p = p.replace('''        ProgressiveMediaSource.Factory(
            cached(youtubeHttpFactory(rangeParameter = false, rnParameter = true))
        )''',
'''        ProgressiveMediaSource.Factory(
            cacheless(youtubeHttpFactory(rangeParameter = false, rnParameter = true))
        )''')
assert 'cacheless(youtubeHttpFactory(rangeParameter = true' in p
pds.write_text(p, encoding='utf-8')

# 4) bump version
g = Path('PipePipeClient/app/build.gradle')
gs = g.read_text(encoding='utf-8')
gs = gs.replace('def baseVersionCode = 1115', 'def baseVersionCode = 1116')
gs = gs.replace('def appVersionName = "5.7.1"', 'def appVersionName = "5.7.2"')
g.write_text(gs, encoding='utf-8')
print('YouTube fixes applied; version 5.7.2 (1116)')
