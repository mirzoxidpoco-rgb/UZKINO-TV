package com.uzkino.app

import android.app.AlertDialog
import android.content.*
import android.content.res.Configuration
import android.net.Uri
import android.os.Bundle
import android.view.*
import android.view.inputmethod.EditorInfo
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

data class MediaItem(val id: Int, val title: String, val origTitle: String, val sub: String, val img: String, val streamUrl: String, val isTv: Boolean, val tvgId: String = "")

class MainActivity : AppCompatActivity() {
    private val curVer = 1
    private val apiKey = "235e9d68690d15fb7e663fff41f87b9d"
    private val u1 = "https://api." + "themoviedb.org/3"
    private val u2 = "https://image." + "tmdb.org/t/p/w500"
    private val jp = "https://jacred." + "xyz/api/v1.0/torrents?search="
    private val updUrl = "https://raw." + "https://githubusercontent.com"
    private val tsBase = "http://127.0." + "0.1:8090/stream?link="
    private val allItems = mutableListOf<MediaItem>()
    private val shownItems = mutableListOf<MediaItem>()
    private val epgNow = mutableMapOf<String, String>()
    private lateinit var adapter: MediaAdapter
    private var isUz = true
    private var isIptv = false

    private val pickFile = registerForActivityResult(ActivityResultContracts.GetContent()) { uri: Uri? ->
        uri?.let {
            try {
                val text = contentResolver.openInputStream(it)?.bufferedReader()?.readText() ?: ""
                if (text.isNotEmpty()) {
                    getSharedPreferences("uzkino", MODE_PRIVATE).edit().putString("m3u_data", text).apply()
                    parseM3u(text)
                }
            } catch (_: Exception) {}
        }
    }

    override fun onCreate(s: Bundle?) {
        super.onCreate(s)
        TorrManager.start(this)
        setContentView(R.layout.activity_main)
        val rv = findViewById<RecyclerView>(R.id.recyclerView)
        rv.layoutManager = GridLayoutManager(this, if (resources.configuration.orientation == Configuration.ORIENTATION_LANDSCAPE) 5 else 2)
        adapter = MediaAdapter(shownItems) { item ->
            if (item.isTv) openPlayer(item.id, item.title, item.sub, item.streamUrl, true)
            else searchTorrents(item)
        }
        rv.adapter = adapter

        val tabMovies = findViewById<TextView>(R.id.tabMovies)
        val tabIptv = findViewById<TextView>(R.id.tabIptv)
        val btnPlaylist = findViewById<TextView>(R.id.btnPlaylist)
        val search = findViewById<EditText>(R.id.searchInput)
        val langBtn = findViewById<TextView>(R.id.langBtn)

        tabMovies.setOnClickListener {
            isIptv = false; tabMovies.setTextColor(0xFF00E5FF.toInt()); tabIptv.setTextColor(0xFFFFFFFF.toInt()); btnPlaylist.visibility = View.GONE
            loadMovies(search.text.toString().trim())
        }
        tabIptv.setOnClickListener {
            isIptv = true; tabIptv.setTextColor(0xFF00E5FF.toInt()); tabMovies.setTextColor(0xFFFFFFFF.toInt()); btnPlaylist.visibility = View.VISIBLE
            val sp = getSharedPreferences("uzkino", MODE_PRIVATE)
            val saved = sp.getString("m3u_data", "") ?: ""
            val epgUrl = sp.getString("epg_url", "") ?: ""
            if (epgUrl.isNotEmpty() && epgNow.isEmpty()) downloadEpg(epgUrl)
            if (saved.isNotEmpty()) parseM3u(saved) else showPlaylistDialog()
        }
        btnPlaylist.setOnClickListener { showPlaylistDialog() }
        langBtn.setOnClickListener {
            isUz = !isUz; langBtn.text = if (isUz) "UZ" else "RU"; tabMovies.text = if (isUz) "Кино" else "Фильмы"; search.hint = if (isUz) "Қидириш..." else "Поиск..."
            if (!isIptv) loadMovies(search.text.toString().trim())
        }
        search.setOnEditorActionListener { v, id, _ ->
            if (id == EditorInfo.IME_ACTION_SEARCH) {
                val q = v.text.toString().trim()
                if (isIptv) {
                    shownItems.clear()
                    shownItems.addAll(if (q.isEmpty()) allItems else allItems.filter { it.title.contains(q, true) })
                    adapter.notifyDataSetChanged()
                } else loadMovies(q)
                true
            } else false
        }
        loadMovies("")
        checkUpdate()
    }

    private fun checkUpdate() {
        CoroutineScope(Dispatchers.IO).launch {
            try {
                val res = OkHttpClient().newCall(Request.Builder().url(updUrl).build()).execute().body?.string() ?: return@launch
                val o = JSONObject(res)
                val newVer = o.optInt("versionCode", 1)
                val apkUrl = o.optString("apkUrl", "")
                val notes = o.optString("notes", "")
                if (newVer > curVer && apkUrl.startsWith("http")) {
                    withContext(Dispatchers.Main) {
                        AlertDialog.Builder(this@MainActivity)
                            .setTitle(if (isUz) "Янги версия мавжуд!" else "Доступно обновление!")
                            .setMessage(notes)
                            .setPositiveButton(if (isUz) "Янгилаш" else "Обновить") { _, _ -> startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(apkUrl))) }
                            .setNegativeButton(if (isUz) "Кейинроқ" else "Позже", null).show()
                    }
                }
            } catch (_: Exception) {}
        }
    }

    private fun openPlayer(id: Int, title: String, epg: String, url: String, isStream: Boolean) {
        startActivity(Intent(this, PlayerActivity::class.java).putExtra("ID", id).putExtra("TITLE", title).putExtra("EPG", epg).putExtra("URL", url).putExtra("ISTV", isStream))
    }

    private fun searchTorrents(item: MediaItem) {
        Toast.makeText(this, if (isUz) "Торрентлар қидирилмоқда..." else "Поиск торрентов...", Toast.LENGTH_SHORT).show()
        CoroutineScope(Dispatchers.IO).launch {
            val titles = mutableListOf<String>()
            val magnets = mutableListOf<String>()
            titles.add(if (isUz) "▶ Онлайн сервер (Тезкор)" else "▶ Онлайн сервер (Быстрый)")
            magnets.add("")
            try {
                val q = URLEncoder.encode(item.origTitle.ifEmpty { item.title }, "UTF-8")
                val res = OkHttpClient().newCall(Request.Builder().url(jp + q).build()).execute().body?.string() ?: "{}"
                val arr = JSONObject(res).optJSONArray("Results") ?: JSONArray()
                for (i in 0 until minOf(arr.length(), 15)) {
                    val o = arr.getJSONObject(i)
                    val t = o.optString("Title", "")
                    val mag = o.optString("MagnetUri", "")
                    val sz = o.optLong("Size", 0) / (1024 * 1024)
                    val sd = o.optInt("Seeders", 0)
                    if (mag.startsWith("magnet:")) {
                        titles.add("[$sd▲ | ${sz}MB] $t")
                        magnets.add(mag)
                    }
                }
            } catch (_: Exception) {}
            withContext(Dispatchers.Main) {
                AlertDialog.Builder(this@MainActivity).setTitle(item.title).setItems(titles.toTypedArray()) { _, w ->
                    if (w == 0) openPlayer(item.id, item.title, item.sub, "", false)
                    else {
                        val enc = URLEncoder.encode(magnets[w], "UTF-8")
                        openPlayer(item.id, item.title, "TorrServer 4K", tsBase + enc + "&index=1&play", true)
                    }
                }.show()
            }
        }
    }

    private fun showPlaylistDialog() {
        val opts = if (isUz) arrayOf("1. M3U плейлист (URL орқали)", "2. M3U плейлист (Қурилмадан файл)", "3. EPG теледастур URL киритиш") else arrayOf("1. M3U плейлист (по URL)", "2. M3U плейлист (файл с устройства)", "3. Указать EPG URL")
        AlertDialog.Builder(this).setTitle("IPTV / EPG").setItems(opts) { _, w ->
            if (w == 0) askUrl("M3U URL", "http://.../playlist.m3u") { downloadM3u(it) }
            else if (w == 1) pickFile.launch("*/*")
            else askUrl("EPG XML URL", "http://.../epg.xml") { getSharedPreferences("uzkino", MODE_PRIVATE).edit().putString("epg_url", it).apply(); downloadEpg(it) }
        }.show()
    }

    private fun askUrl(t: String, h: String, ok: (String) -> Unit) {
        val inp = EditText(this); inp.hint = h
        AlertDialog.Builder(this).setTitle(t).setView(inp).setPositiveButton("OK") { _, _ -> val u = inp.text.toString().trim(); if (u.isNotEmpty()) ok(u) }.show()
    }

    private fun downloadM3u(url: String) {
        CoroutineScope(Dispatchers.IO).launch {
            try {
                val text = OkHttpClient().newCall(Request.Builder().url(url).build()).execute().body?.string() ?: ""
                if (text.isNotEmpty()) { getSharedPreferences("uzkino", MODE_PRIVATE).edit().putString("m3u_data", text).apply(); withContext(Dispatchers.Main) { parseM3u(text) } }
            } catch (_: Exception) {}
        }
    }

    private fun downloadEpg(url: String) {
        CoroutineScope(Dispatchers.IO).launch {
            try {
                val bytes = OkHttpClient().newCall(Request.Builder().url(url).build()).execute().body?.bytes() ?: return@launch
                val xml = if (url.endsWith(".gz")) GZIPInputStream(bytes.inputStream()).bufferedReader().readText() else String(bytes)
                val p = XmlPullParserFactory.newInstance().newPullParser(); p.setInput(StringReader(xml))
                val now = SimpleDateFormat("yyyyMMddHHmmss", Locale.US).format(Date())
