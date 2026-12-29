package com.uzkino.app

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
        val isLand = resources.configuration.orientation == Configuration.ORIENTATION_LANDSCAPE
        rv.layoutManager = GridLayoutManager(this, if (isLand) 5 else 2)

        adapter = MediaAdapter(shownItems) { item ->
            if (item.type == "iptv") openPlayer(item.id, item.title, item.sub, item.streamUrl, true, "movie")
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
        checkUpdate()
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
        } else {
            loadCatalog(tab, "")
        }
    }

    private fun showSearchDialog() {
        val inp = EditText(this)
        inp.hint = if (isUz) "Номини ёзинг..." else "Введите название..."
        AlertDialog.Builder(this)
            .setTitle(if (isUz) "Қидирув" else "Поиск")
            .setView(inp)
            .setPositiveButton("OK") { _, _ ->
                val q = inp.text.toString().trim()
                if (curTab == "iptv") {
                    shownItems.clear()
                    shownItems.addAll(if (q.isEmpty()) allItems else allItems.filter { it.title.contains(q, true) })
                    adapter.notifyDataSetChanged()
                } else {
                    loadCatalog(curTab, q)
                }
            }.show()
    }

    private fun showSettingsDialog() {
        val opts = if (isUz) arrayOf(
            "🌐 Тил: Ўзбекча (Русчага ўтказиш)",
            "📺 IPTV: M3U плейлист (URL орқали)",
            "📁 IPTV: M3U плейлист (Қурилмадан файл)",
            "📅 IPTV: EPG теледастур URL киритиш",
            "🔄 Илова янгиланишини текшириш (v2.0)"
        ) else arrayOf(
            "🌐 Язык: Русский (Переключить на Узб)",
            "📺 IPTV: M3U плейлист (по URL)",
            "📁 IPTV: M3U плейлист (файл с устройства)",
            "📅 IPTV: Указать EPG URL",
            "🔄 Проверить обновления (v2.0)"
        )
        AlertDialog.Builder(this)
            .setTitle(if (isUz) "Созламалар" else "Настройки")
            .setItems(opts) { _, w ->
                when (w) {
                    0 -> {
                        isUz = !isUz
                        getSharedPreferences("uzkino", MODE_PRIVATE).edit().putBoolean("is_uz", isUz).apply()
                        updateLangLabels()
                        selectTab(curTab)
                    }
                    1 -> askUrl("M3U URL", "http://.../playlist.m3u") { downloadM3u(it) }
                    2 -> pickFile.launch("*/*")
                    3 -> askUrl("EPG XML URL", "http://.../epg.xml") {
                        getSharedPreferences("uzkino", MODE_PRIVATE).edit().putString("epg_url", it).apply()
                        downloadEpg(it)
                    }
                    4 -> checkUpdate(true)
                }
            }.show()
    }

    private fun checkUpdate(manual: Boolean = false) {
        CoroutineScope(Dispatchers.IO).launch {
            try {
                val res = OkHttpClient().newCall(Request.Builder().url(updUrl).build()).execute().body?.string() ?: return@launch
                val o = JSONObject(res)
                val newVer = o.optInt("versionCode", 2)
                val apkUrl = o.optString("apkUrl", "")
                val notes = o.optString("notes", "")
                withContext(Dispatchers.Main) {
                    if (newVer > curVer && apkUrl.startsWith("http")) {
                        AlertDialog.Builder(this@MainActivity)
                            .setTitle(if (isUz) "Янги версия мавжуд!" else "Доступно обновление!")
                            .setMessage(notes)
                            .setPositiveButton(if (isUz) "Янгилаш" else "Обновить") { _, _ -> startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(apkUrl))) }
                            .setNegativeButton(if (isUz) "Кейинроқ" else "Позже", null).show()
                    } else if (manual) {
                        Toast.makeText(this@MainActivity, if (isUz) "Сизда энг сўнгги версия" else "У вас последняя версия", Toast.LENGTH_SHORT).show()
                    }
                }
            } catch (_: Exception) {}
        }
    }

    private fun openPlayer(id: Int, title: String, epg: String, url: String, isStream: Boolean, mediaType: String) {
        startActivity(Intent(this, PlayerActivity::class.java).putExtra("ID", id).putExtra("TITLE", title).putExtra("EPG", epg).putExtra("URL", url).putExtra("ISTV", isStream).putExtra("MTYPE", mediaType))
    }

    private fun searchTorrents(item: MediaItem) {
        Toast.makeText(this, if (isUz) "Манбалар қидирилмоқда..." else "Поиск источников...", Toast.LENGTH_SHORT).show()
        CoroutineScope(Dispatchers.IO).launch {
            val titles = mutableListOf<String>()
            val magnets = mutableListOf<String>()
            titles.add(if (isUz) "▶ Онлайн плеер (Тезкор)" else "▶ Онлайн плеер (Быстрый)")
            magnets.add("")
            try {
                val q = URLEncoder.encode(item.title, "UTF-8")
                val res = OkHttpClient().newCall(Request.Builder().url(jp + q).build()).execute().body?.string() ?: "{}"
                val obj = JSONObject(res)
                val keys = obj.keys()
                while (keys.hasNext()) {
                    val arr = obj.optJSONArray(keys.next()) ?: continue
                    for (i in 0 until minOf(arr.length(), 8)) {
                        val o = arr.getJSONObject(i)
                        val mag = o.optString("Magnet", "")
                        if (mag.startsWith("magnet:")) {
                            titles.add("[${o.optString("Seeds", "0")}▲ | ${o.optString("Size", "")}] ${o.optString("Name", "")}")
                            magnets.add(mag)
                        }
                    }
                }
