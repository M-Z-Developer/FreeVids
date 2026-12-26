from pathlib import Path

p = Path('PipePipeClient/app/src/main/java/org/schabi/newpipe/player/helper/PlayerDataSource.kt')
s = p.read_text(encoding='utf-8')

if 'honour the disk cache' in s:
    print('already patched')
    raise SystemExit(0)

old = '''    private fun source(headers: Map<String, String>, cache: Boolean): DataSource.Factory =
        // FreeVids: never wrap streaming in the on-disk ExoPlayer cache. Reusing a partial cached
        // chunk made videos freeze at the cached position until app data was cleared.
        httpFactory(headers).let { cacheless(it) }'''
new = '''    private fun source(headers: Map<String, String>, cache: Boolean): DataSource.Factory =
        // YouTube uses its own cacheless factories and live streams pass cache=false; for regular
        // streams we honour the disk cache so already-downloaded bytes make resuming a partially
        // watched PeerTube fragmented MP4 instant instead of re-reading from the start.
        if (cache) cached(httpFactory(headers)) else cacheless(httpFactory(headers))'''
assert old in s, 'source block missing'
s = s.replace(old, new, 1)
p.write_text(s, encoding='utf-8')
print('cache patch OK')
