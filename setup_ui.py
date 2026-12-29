import os, base64, urllib.request

d = lambda s: base64.b64decode(s).decode()
ns = d("aHR0cDovL3NjaGVtYXMuYW5kcm9pZC5jb20vYXBrL3Jlcy9hbmRyb2lk")
ap = d("aHR0cDovL3NjaGVtYXMuYW5kcm9pZC5jb20vYXBrL3Jlcw==").replace("/res", "/res-auto")

for p in ["app/src/main/java/com/uzkino/app", "app/src/main/res/layout", "app/src/main/res/drawable", "app/src/main/res/mipmap-anydpi-v26", "app/src/main/jniLibs/arm64-v8a", "app/src/main/jniLibs/armeabi-v7a"]:
    os.makedirs(p, exist_ok=True)

try:
    urllib.request.urlretrieve("https://github.com", "app/src/main/jniLibs/arm64-v8a/libtorrserver.so")
    urllib.request.urlretrieve("https://github.com", "app/src/main/jniLibs/armeabi-v7a/libtorrserver.so")
except:
    pass

open("settings.gradle","w").write('pluginManagement{repositories{google();mavenCentral();gradlePluginPortal()}}\ndependencyResolutionManagement{repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS);repositories{google();mavenCentral()}}\nrootProject.name="UzKino"\ninclude ":app"\n')
open("build.gradle","w").write('plugins{id "com.android.application" version "8.2.2" apply false;id "org.jetbrains.kotlin.android" version "1.9.22" apply false}\n')
open("gradle.properties","w").write('org.gradle.jvmargs=-Xmx2048m\nandroid.useAndroidX=true\n')

open("app/build.gradle","w").write('''plugins {
    id 'com.android.application'
    id 'org.jetbrains.kotlin.android'
}
android {
    namespace 'com.uzkino.app'
    compileSdk 34
    defaultConfig {
        applicationId "com.uzkino.app"
        minSdk 21
        targetSdk 34
        versionCode 2
        versionName "2.0"
        ndk { abiFilters 'armeabi-v7a', 'arm64-v8a', 'x86', 'x86_64' }
    }
    packagingOptions { jniLibs { useLegacyPackaging = true } }
    compileOptions {
        sourceCompatibility JavaVersion.VERSION_1_8
        targetCompatibility JavaVersion.VERSION_1_8
    }
    kotlinOptions { jvmTarget = '1.8' }
}
dependencies {
    implementation 'androidx.core:core-ktx:1.12.0'
    implementation 'androidx.appcompat:appcompat:1.6.1'
    implementation 'androidx.cardview:cardview:1.0.0'
    implementation 'androidx.recyclerview:recyclerview:1.3.2'
    implementation 'com.github.bumptech.glide:glide:4.16.0'
    implementation 'com.squareup.okhttp3:okhttp:4.12.0'
    implementation 'org.jetbrains.kotlinx:kotlinx-coroutines-android:1.7.3'
    implementation 'androidx.media3:media3-exoplayer:1.2.1'
    implementation 'androidx.media3:media3-exoplayer-hls:1.2.1'
    implementation 'androidx.media3:media3-ui:1.2.1'
}''')

open("app/src/main/res/drawable/ic_uzkino.xml","w").write(f'<?xml version="1.0" encoding="utf-8"?><vector xmlns:android="{ns}" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108"><path android:fillColor="#0B0E17" android:pathData="M0,0h108v108h-108z"/><path android:fillColor="#00E5FF" android:pathData="M34,32 L42,32 L42,58 C42,66 47,70 54,70 C61,70 66,66 66,58 L66,32 L74,32 L74,58 C74,71 66,78 54,78 C42,78 34,71 34,58 Z"/><path android:fillColor="#00E5FF" android:pathData="M49,42 L63,50 L49,58 Z"/></vector>')
open("app/src/main/res/drawable/tv_banner.xml","w").write(f'<?xml version="1.0" encoding="utf-8"?><layer-list xmlns:android="{ns}"><item><shape><solid android:color="#0B0E17"/></shape></item><item android:drawable="@drawable/ic_uzkino" android:gravity="center"/></layer-list>')
open("app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml","w").write(f'<?xml version="1.0" encoding="utf-8"?><adaptive-icon xmlns:android="{ns}"><background android:drawable="@drawable/ic_uzkino"/><foreground android:drawable="@drawable/ic_uzkino"/></adaptive-icon>')

open("app/src/main/AndroidManifest.xml","w").write(f'''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="{ns}">
    <uses-permission android:name="android.permission.INTERNET"/>
    <uses-feature android:name="android.software.leanback" android:required="false"/>
    <uses-feature android:name="android.hardware.touchscreen" android:required="false"/>
    <application
        android:label="UzKino"
        android:icon="@mipmap/ic_launcher"
        android:banner="@drawable/tv_banner"
        android:extractNativeLibs="true"
        android:theme="@style/Theme.AppCompat.NoActionBar"
        android:usesCleartextTraffic="true">
        <activity android:name=".MainActivity" android:exported="true" android:configChanges="orientation|screenSize|keyboardHidden">
            <intent-filter>
                <action android:name="android.intent.action.MAIN"/>
                <category android:name="android.intent.category.LAUNCHER"/>
                <category android:name="android.intent.category.LEANBACK_LAUNCHER"/>
            </intent-filter>
        </activity>
        <activity android:name=".PlayerActivity" android:exported="false" android:screenOrientation="sensorLandscape" android:configChanges="orientation|screenSize|keyboardHidden"/>
    </application>
</manifest>''')

open("app/src/main/res/drawable/nav_bg.xml","w").write(f'<?xml version="1.0" encoding="utf-8"?><selector xmlns:android="{ns}"><item android:state_focused="true"><shape><solid android:color="#1E293B"/><stroke android:width="2dp" android:color="#00E5FF"/><corners android:radius="20dp"/></shape></item><item android:state_selected="true"><shape><solid android:color="#00E5FF"/><corners android:radius="20dp"/></shape></item><item><shape><solid android:color="#151B2B"/><corners android:radius="20dp"/></shape></item></selector>')
open("app/src/main/res/drawable/card_bg.xml","w").write(f'<?xml version="1.0" encoding="utf-8"?><selector xmlns:android="{ns}"><item android:state_focused="true"><shape><solid android:color="#1E293B"/><stroke android:width="3dp" android:color="#00E5FF"/><corners android:radius="16dp"/></shape></item><item><shape><solid android:color="#131826"/><corners android:radius="16dp"/></shape></item></selector>')
open("app/src/main/res/drawable/badge_bg.xml","w").write(f'<?xml version="1.0" encoding="utf-8"?><shape xmlns:android="{ns}"><solid android:color="#CC0B0E17"/><corners android:radius="8dp"/></shape>')

open("app/src/main/res/layout/activity_main.xml","w").write(f'<?xml version="1.0" encoding="utf-8"?><LinearLayout xmlns:android="{ns}" android:layout_width="match_parent" android:layout_height="match_parent" android:orientation="vertical" android:background="#0B0E17" android:padding="14dp"><LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content" android:orientation="horizontal" android:gravity="center_vertical" android:paddingBottom="12dp"><TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="UZKINO" android:fontFamily="sans-serif-black" android:textColor="#00E5FF" android:textSize="22sp" android:letterSpacing="0.08" android:paddingEnd="14dp"/><HorizontalScrollView android:layout_width="0dp" android:layout_height="wrap_content" android:layout_weight="1" android:scrollbars="none"><LinearLayout android:layout_width="wrap_content" android:layout_height="wrap_content" android:orientation="horizontal"><TextView android:id="@+id/tabMovies" android:layout_width="wrap_content" android:layout_height="38dp" android:background="@drawable/nav_bg" android:fontFamily="sans-serif-medium" android:gravity="center" android:paddingHorizontal="16dp" android:text="Фильмлар" android:textColor="#FFFFFF" android:textSize="14sp" android:focusable="true" android:clickable="true"/><TextView android:id="@+id/tabSeries" android:layout_width="wrap_content" android:layout_height="38dp" android:layout_marginStart="8dp" android:background="@drawable/nav_bg" android:fontFamily="sans-serif-medium" android:gravity="center" android:paddingHorizontal="16dp" android:text="Сериаллар" android:textColor="#FFFFFF" android:textSize="14sp" android:focusable="true" android:clickable="true"/><TextView android:id="@+id/tabCartoons" android:layout_width="wrap_content" android:layout_height="38dp" android:layout_marginStart="8dp" android:background="@drawable/nav_bg" android:fontFamily="sans-serif-medium" android:gravity="center" android:paddingHorizontal="16dp" android:text="Мультфильм" android:textColor="#FFFFFF" android:textSize="14sp" android:focusable="true" android:clickable="true"/><TextView android:id="@+id/tabIptv" android:layout_width="wrap_content" android:layout_height="38dp" android:layout_marginStart="8dp" android:background="@drawable/nav_bg" android:fontFamily="sans-serif-medium" android:gravity="center" android:paddingHorizontal="16dp" android:text="IPTV" android:textColor="#FFFFFF" android:textSize="14sp" android:focusable="true" android:clickable="true"/><TextView android:id="@+id/btnSearch" android:layout_width="wrap_content" android:layout_height="38dp" android:layout_marginStart="8dp" android:background="@drawable/nav_bg" android:fontFamily="sans-serif-medium" android:gravity="center" android:paddingHorizontal="14dp" android:text="🔍" android:textColor="#FFFFFF" android:textSize="15sp" android:focusable="true" android:clickable="true"/><TextView android:id="@+id/btnSettings" android:layout_width="wrap_content" android:layout_height="38dp" android:layout_marginStart="8dp" android:background="@drawable/nav_bg" android:fontFamily="sans-serif-medium" android:gravity="center" android:paddingHorizontal="14dp" android:text="⚙️" android:textColor="#FFFFFF" android:textSize="15sp" android:focusable="true" android:clickable="true"/></LinearLayout></HorizontalScrollView></LinearLayout><androidx.recyclerview.widget.RecyclerView android:id="@+id/recyclerView" android:layout_width="match_parent" android:layout_height="match_parent" android:clipToPadding="false"/></LinearLayout>')
open("app/src/main/java/com/uzkino/app/MainActivity.kt","w").write('''package com.uzkino.app
import android.app.AlertDialog
import android.content.*
import android.content.res.Configuration
import android.net.Uri
import android.os.Bundle
import android.view.*
import android.widget.*
import androidx.activity.result.contract.ActivityResultContracts
import androidx.appcompat.app.AppCompatActivity
import androidx.recyclerview.widget.*
import com.bumptech.glide.Glide
import kotlinx.coroutines.*
import okhttp3.*
import org.json.*
import org.xmlpull.v1.*
import java.io.StringReader
import java.net.URLEncoder
import java.text.SimpleDateFormat
import java.util.*
import java.util.zip.GZIPInputStream

data class MediaItem(val id: Int, val title: String, val origTitle: String, val sub: String, val rating: String, val img: String, val streamUrl: String, val type: String, val tvgId: String = "")

class MainActivity : AppCompatActivity() {
    private val curVer = 2
    private val apiKey = "235e9d68690d15fb7e663fff41f87b9d"
    private val u1 = "https://api." + "themoviedb.org/3"
    private val u2 = "https://image." + "tmdb.org/t/p/w500"
    private val jp = "https://torapi." + "vercel.app/api/search/title/all?query="
    private val updUrl = "https://raw." + "https://githubusercontent.com"
    private val tsBase = "http://127.0." + "0.1:8090/stream?link="
    private val allItems = mutableListOf<MediaItem>()
    private val shownItems = mutableListOf<MediaItem>()
    private val epgNow = mutableMapOf<String, String>()
    private lateinit var adapter: MediaAdapter
    private var isUz = true
    private var curTab = "movie"
    private lateinit var tabMovies: TextView
    private lateinit var tabSeries: TextView
    private lateinit var tabCartoons: TextView
    private lateinit var tabIptv: TextView

    private val pickFile = registerForActivityResult(ActivityResultContracts.GetContent()) { uri: Uri? ->
        uri?.let {
            try {
                val text = contentResolver.openInputStream(it)?.bufferedReader()?.readText() ?: ""
                if (text.isNotEmpty()) {
                    getSharedPreferences("uzkino", MODE_PRIVATE).edit().putString("m3u_data", text).apply()
                    if (curTab == "iptv") parseM3u(text)
                    Toast.makeText(this, "OK", Toast.LENGTH_SHORT).show()
                }
            } catch (_: Exception) {}
        }
    }

    override fun onCreate(s: Bundle?) {
        super.onCreate(s)
        TorrManager.start(this)
        setContentView(R.layout.activity_main)
        isUz = getSharedPreferences("uzkino", MODE_PRIVATE).getBoolean("is_uz", true)
        val rv = findViewById<RecyclerView>(R.id.recyclerView)
        rv.layoutManager = GridLayoutManager(this, if (resources.configuration.orientation == Configuration.ORIENTATION_LANDSCAPE) 5 else 2)
        adapter = MediaAdapter(shownItems) { item ->
            if (item.type == "iptv") openPlayer(item.id, item.title, item.sub, item.streamUrl, true)
            else searchTorrents(item)
        }
        rv.adapter = adapter
        tabMovies = findViewById(R.id.tabMovies)
        tabSeries = findViewById(R.id.tabSeries)
        tabCartoons = findViewById(R.id.tabCartoons)
        tabIptv = findViewById(R.id.tabIptv)
        tabMovies.setOnClickListener { selectTab("movie") }
        tabSeries.setOnClickListener { selectTab("tv") }
        tabCartoons.setOnClickListener { selectTab("cartoon") }
        tabIptv.setOnClickListener { selectTab("iptv") }
        findViewById<TextView>(R.id.btnSearch).setOnClickListener { showSearchDialog() }
        findViewById<TextView>(R.id.btnSettings).setOnClickListener { showSettingsDialog() }
        updateLangLabels()
        selectTab("movie")
        checkUpdate(false)
    }

    private fun updateLangLabels() {
        tabMovies.text = if (isUz) "Фильмлар" else "Фильмы"
        tabSeries.text = if (isUz) "Сериаллар" else "Сериалы"
        tabCartoons.text = if (isUz) "Мультфильм" else "Мультфильмы"
    }

    private fun selectTab(tab: String) {
        curTab = tab
        listOf(tabMovies to "movie", tabSeries to "tv", tabCartoons to "cartoon", tabIptv to "iptv").forEach { (v, t) ->
            v.isSelected = (t == tab)
            v.setTextColor(if (t == tab) 0xFF0B0E17.toInt() else 0xFFFFFFFF.toInt())
        }
        if (tab == "iptv") {
            val sp = getSharedPreferences("uzkino", MODE_PRIVATE)
            val saved = sp.getString("m3u_data", "") ?: ""
            val epgUrl = sp.getString("epg_url", "") ?: ""
            if (epgUrl.isNotEmpty() && epgNow.isEmpty()) downloadEpg(epgUrl)
            if (saved.isNotEmpty()) parseM3u(saved) else showSettingsDialog()
        } else loadCatalog(tab, "")
    }

    private fun showSearchDialog() {
        val inp = EditText(this); inp.hint = if (isUz) "Номини ёзинг..." else "Введите название..."
        AlertDialog.Builder(this).setTitle(if (isUz) "Қидирув" else "Поиск").setView(inp).setPositiveButton("OK") { _, _ ->
            val q = inp.text.toString().trim()
            if (curTab == "iptv") {
                shownItems.clear()
                shownItems.addAll(if (q.isEmpty()) allItems else allItems.filter { it.title.contains(q, true) })
                adapter.notifyDataSetChanged()
            } else loadCatalog(curTab, q)
        }.show()
    }

    private fun showSettingsDialog() {
        val opts = if (isUz) arrayOf("🌐 Тил: Ўзбекча (Русчага ўтказиш)", "📺 IPTV: M3U плейлист (URL)", "📁 IPTV: M3U плейлист (Файл)", "📅 IPTV: EPG URL киритиш", "🔄 Янгилашни текшириш (v2.0)")
        else arrayOf("🌐 Язык: Русский (Сменить на Узб)", "📺 IPTV: M3U плейлист (URL)", "📁 IPTV: M3U плейлист (Файл)", "📅 IPTV: Указать EPG URL", "🔄 Проверить обновления (v2.0)")
        AlertDialog.Builder(this).setTitle(if (isUz) "Созламалар" else "Настройки").setItems(opts) { _, w ->
            when (w) {
                0 -> { isUz = !isUz; getSharedPreferences("uzkino", MODE_PRIVATE).edit().putBoolean("is_uz", isUz).apply(); updateLangLabels(); selectTab(curTab) }
                1 -> askUrl("M3U URL", "http://.../playlist.m3u") { downloadM3u(it) }
                2 -> pickFile.launch("*/*")
                3 -> askUrl("EPG XML URL", "http://.../epg.xml") { getSharedPreferences("uzkino", MODE_PRIVATE).edit().putString("epg_url", it).apply(); downloadEpg(it) }
                4 -> checkUpdate(true)
            }
        }.show()
    }

    private fun checkUpdate(manual: Boolean) {
        CoroutineScope(Dispatchers.IO).launch {
            try {
                val o = JSONObject(OkHttpClient().newCall(Request.Builder().url(updUrl).build()).execute().body?.string() ?: return@launch)
                val newVer = o.optInt("versionCode", 2); val apkUrl = o.optString("apkUrl", ""); val notes = o.optString("notes", "")
                withContext(Dispatchers.Main) {
                    if (newVer > curVer && apkUrl.startsWith("http")) {
                        AlertDialog.Builder(this@MainActivity).setTitle(if (isUz) "Янги версия!" else "Обновление!").setMessage(notes)
                            .setPositiveButton("OK") { _, _ -> startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(apkUrl))) }.show()
                    } else if (manual) Toast.makeText(this@MainActivity, if (isUz) "Энг сўнгги версия" else "Последняя версия", Toast.LENGTH_SHORT).show()
                }
            } catch (_: Exception) {}
        }
    }

    private fun openPlayer(id: Int, title: String, epg: String, url: String, isStream: Boolean) {
        startActivity(Intent(this, PlayerActivity::class.java).putExtra("ID", id).putExtra("TITLE", title).putExtra("EPG", epg).putExtra("URL", url).putExtra("ISTV", isStream))
    }

    private fun searchTorrents(item: MediaItem) {
        Toast.makeText(this, if (isUz) "Қидирилмоқда..." else "Поиск...", Toast.LENGTH_SHORT).show()
        CoroutineScope(Dispatchers.IO).launch {
            val titles = mutableListOf<String>(); val magnets = mutableListOf<String>()
            titles.add(if (isUz) "▶ Онлайн плеер (Тезкор)" else "▶ Онлайн плеер (Быстрый)"); magnets.add("")
            try {
                val obj = JSONObject(OkHttpClient().newCall(Request.Builder().url(jp + URLEncoder.encode(item.title, "UTF-8")).build()).execute().body?.string() ?: "{}")
                val keys = obj.keys()
                while (keys.hasNext()) {
                    val arr = obj.optJSONArray(keys.next()) ?: continue
                    for (i in 0 until minOf(arr.length(), 8)) {
                        val o = arr.getJSONObject(i); val mag = o.optString("Magnet", "")
                        if (mag.startsWith("magnet:")) { titles.add("[${o.optString("Seeds", "0")}▲ | ${o.optString("Size", "")}] ${o.optString("Name", "")}"); magnets.add(mag) }
                    }
                }
            } catch (_: Exception) {}
            withContext(Dispatchers.Main) {
                AlertDialog.Builder(this@MainActivity).setTitle(item.title).setItems(titles.toTypedArray()) { _, w ->
                    if (w == 0) openPlayer(item.id, item.title, item.sub, "", false)
                    else openPlayer(item.id, item.title, "TorrServer 4K", tsBase + URLEncoder.encode(magnets[w], "UTF-8") + "&index=1&play", true)
                }.show()
            }
        }
    }

    private fun askUrl(t: String, h: String, ok: (String) -> Unit) {
        val inp = EditText(this); inp.hint = h
        AlertDialog.Builder(this).setTitle(t).setView(inp).setPositiveButton("OK") { _, _ -> val u = inp.text.toString().trim(); if (u.isNotEmpty()) ok(u) }.show()
    }

    private fun downloadM3u(url: String) {
        CoroutineScope(Dispatchers.IO).launch {
            try {
                val text = OkHttpClient().newCall(Request.Builder().url(url).build()).execute().body?.string() ?: ""
