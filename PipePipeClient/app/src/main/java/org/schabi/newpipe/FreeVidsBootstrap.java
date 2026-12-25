package org.schabi.newpipe;

import android.content.Context;
import android.content.SharedPreferences;
import android.database.sqlite.SQLiteDatabase;
import android.util.Log;

import androidx.preference.PreferenceManager;

import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.ObjectInputStream;
import java.io.OutputStream;
import java.util.HashSet;
import java.util.Map;
import java.util.Set;

/**
 * Copies the FreeVids starter database and settings into place on first launch,
 * so the app opens ready-configured with the bundled PeerTube instance.
 */
public final class FreeVidsBootstrap {
    private static final String TAG = "FreeVidsBootstrap";
    private static final String STATE_PREFS = "freevids_bootstrap";
    private static final String DONE_KEY = "import_done_v2";
    private static final String ASSET_DIR = "freevids_bootstrap";
    private static final String PLUGIN_REPO =
            "https://github.com/M-Z-Developer/FreeVids-Plugins/releases/download/repo/index.json";
    private static final String DEFAULT_PEERTUBE =
            "{\"instances\":[{\"name\":\"ميون\",\"url\":\"https://meyon.com.ye\"},"
            + "{\"name\":\"TILvids\",\"url\":\"https://tilvids.com\"}]}";

    private FreeVidsBootstrap() {
    }

    public static void apply(final Context context) {
        final SharedPreferences state = context.getSharedPreferences(STATE_PREFS,
                Context.MODE_PRIVATE);
        if (state.getBoolean(DONE_KEY, false)) {
            return;
        }
        try {
            final SharedPreferences prefs =
                    PreferenceManager.getDefaultSharedPreferences(context);

            // 1) starter database, only for a fresh install
            final File dbFile = context.getDatabasePath("newpipe.db");
            final boolean freshInstall = !dbFile.exists() || dbFile.length() == 0;
            final File dbDir = dbFile.getParentFile();
            if (dbDir != null) {
                dbDir.mkdirs();
            }
            if (freshInstall) {
                copyAsset(context, ASSET_DIR + "/newpipe.db", dbFile);
                try {
                    final SQLiteDatabase db = SQLiteDatabase.openDatabase(
                            dbFile.getPath(), null, SQLiteDatabase.OPEN_READWRITE);
                    db.execSQL("UPDATE plugin_services SET repository_url = ?"
                                    + " WHERE repository_url LIKE ?",
                            new Object[]{PLUGIN_REPO, "%PipePipe-builtin-plugins%"});
                    db.close();
                } catch (final Exception e) {
                    Log.w(TAG, "Could not update plugin repository row", e);
                }

                // 2) starter settings, only for a fresh install
                try (InputStream in = context.getAssets()
                        .open(ASSET_DIR + "/newpipe.settings")) {
                    final Object obj = new ObjectInputStream(in).readObject();
                    if (obj instanceof Map) {
                        final SharedPreferences.Editor ed = prefs.edit();
                        for (final Map.Entry<?, ?> entry
                                : ((Map<?, ?>) obj).entrySet()) {
                            if (!(entry.getKey() instanceof String)) {
                                continue;
                            }
                            final String key = (String) entry.getKey();
                            final Object value = entry.getValue();
                            if (value instanceof Boolean) {
                                ed.putBoolean(key, (Boolean) value);
                            } else if (value instanceof String) {
                                ed.putString(key, (String) value);
                            } else if (value instanceof Long) {
                                ed.putLong(key, (Long) value);
                            } else if (value instanceof Integer) {
                                ed.putInt(key, (Integer) value);
                            } else if (value instanceof Float) {
                                ed.putFloat(key, (Float) value);
                            } else if (value instanceof Set) {
                                final Set<String> set = new HashSet<>();
                                for (final Object o : (Set<?>) value) {
                                    if (o != null) {
                                        set.add(o.toString());
                                    }
                                }
                                ed.putStringSet(key, set);
                            }
                        }
                        ed.commit();
                    }
                }
            }

            // 2.5) FreeVids: drop a saved SABR/mweb YouTube client choice so playback uses the
            // reliable direct-URL client
            prefs.edit()
                    .remove("youtube_player_client_key")
                    .remove("youtube_player_client")
                    .remove("youtube_player_client_value")
                    .apply();

            // 3) PeerTube instance list fallback, only when absent
            final String ptKey = "peertube_instance_list";
            if (!prefs.contains(ptKey)) {
                prefs.edit().putString(ptKey, DEFAULT_PEERTUBE).apply();
            }
            Log.i(TAG, "FreeVids starter data applied, fresh=" + freshInstall);
        } catch (final Exception e) {
            Log.e(TAG, "Failed to apply FreeVids starter data", e);
        } finally {
            state.edit().putBoolean(DONE_KEY, true).apply();
        }
    }

    private static void copyAsset(final Context context, final String name,
                                  final File target) throws IOException {
        try (InputStream in = context.getAssets().open(name);
             OutputStream out = new FileOutputStream(target)) {
            final byte[] buffer = new byte[16384];
            int read;
            while ((read = in.read(buffer)) > 0) {
                out.write(buffer, 0, read);
            }
        }
    }
}
