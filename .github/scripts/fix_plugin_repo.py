from pathlib import Path

NEW_REPO = 'https://github.com/M-Z-Developer/FreeVids-Plugins/releases/download/repo/index.json'
OLD_REPO = 'https://github.com/InfinityLoop1308/PipePipe-builtin-plugins/releases/download/repo/index.json'

pm = Path('PipePipeClient/app/src/main/java/org/schabi/newpipe/plugin/PluginManager.kt')
s = pm.read_text(encoding='utf-8')
if OLD_REPO not in s:
    raise SystemExit('builtin repository constant not found')
s = s.replace(OLD_REPO, NEW_REPO)
pm.write_text(s, encoding='utf-8')
print('patched PluginManager.kt')

bs = Path('PipePipeClient/app/src/main/java/org/schabi/newpipe/FreeVidsBootstrap.java')
s = bs.read_text(encoding='utf-8')
const_marker = '    private static final String ASSET_DIR = "freevids_bootstrap";'
if 'FREEVIDS_PLUGIN_REPO' not in s:
    if const_marker not in s:
        raise SystemExit('asset dir constant not found')
    s = s.replace(const_marker, const_marker +
        '\n    private static final String FREEVIDS_PLUGIN_REPO =\n'
        '            "https://github.com/M-Z-Developer/FreeVids-Plugins/releases/download/repo/index.json";', 1)

    copy_marker = '                copyAsset(context, ASSET_DIR + "/newpipe.db", dbFile);'
    if copy_marker not in s:
        raise SystemExit('copyAsset marker not found')
    s = s.replace(copy_marker, copy_marker +
        '\n\n                // Point the bundled PeerTube service row at the FreeVids plugin repository\n'
        '                try (android.database.sqlite.SQLiteDatabase db =\n'
        '                        android.database.sqlite.SQLiteDatabase.openDatabase(\n'
        '                                dbFile.getPath(), null,\n'
        '                                android.database.sqlite.SQLiteDatabase.OPEN_READWRITE)) {\n'
        '                    db.execSQL("UPDATE plugin_services SET repository_url = ?"\n'
        '                            + " WHERE repository_url LIKE ?",\n'
        '                            new Object[]{FREEVIDS_PLUGIN_REPO, "%PipePipe-builtin-plugins%"});\n'
        '                    db.close();\n'
        '                } catch (final Exception ignored) {\n'
        '                    // the row is only used for display; ignore\n'
        '                }', 1)
    bs.write_text(s, encoding='utf-8')
    print('patched FreeVidsBootstrap.java')
else:
    print('bootstrap already patched')
