package com.uzkino.app

import android.graphics.Color
import android.os.*
import android.view.*
import android.webkit.*
import android.widget.*
import androidx.appcompat.app.AppCompatActivity
import androidx.media3.common.*
import androidx.media3.exoplayer.ExoPlayer
import androidx.media3.ui.PlayerView
import com.bumptech.glide.Glide
import kotlinx.coroutines.*
import okhttp3.*
import org.json.JSONObject
import java.text.SimpleDateFormat
import java.util.*

class PlayerActivity : AppCompatActivity() {
    private var player: ExoPlayer? = null
    private val handler = Handler(Looper.getMainLooper())
    private lateinit var hudText: TextView
    private lateinit var saverBox: FrameLayout
    private lateinit var saverImg: ImageView
    private lateinit var saverTitle: TextView
    private lateinit var saverClock: TextView
    private var weatherStr = ""
    private val posters = mutableListOf<Pair<String, String>>()
    private var posterIdx = 0

    private val clockTask = object : Runnable {
        override fun run() {
            val time = SimpleDateFormat("HH:mm", Locale.getDefault()).format(Date())
            val txt = if (weatherStr.isNotEmpty()) "$weatherStr  |  $time" else time
            hudText.text = txt
            if (::saverClock.isInitialized) saverClock.text = txt
            handler.postDelayed(this, 10000)
        }
    }

    private val startSaver = Runnable {
        if (posters.isNotEmpty()) {
            saverBox.visibility = View.VISIBLE
            handler.post(rotatePoster)
        }
    }

    private val rotatePoster = object : Runnable {
        override fun run() {
            if (saverBox.visibility == View.VISIBLE && posters.isNotEmpty()) {
                val item = posters[posterIdx++ % posters.size]
                Glide.with(this@PlayerActivity).load(item.first).into(saverImg)
                saverTitle.text = item.second
                handler.postDelayed(this, 8000)
            }
        }
    }

    private fun resetIdle() {
        handler.removeCallbacks(startSaver)
        handler.removeCallbacks(rotatePoster)
        if (::saverBox.isInitialized) saverBox.visibility = View.GONE
        handler.postDelayed(startSaver, 300000L)
    }

    override fun dispatchTouchEvent(ev: MotionEvent?): Boolean {
        if (::saverBox.isInitialized && saverBox.visibility == View.VISIBLE) { resetIdle(); return true }
        resetIdle()
        return super.dispatchTouchEvent(ev)
    }

    override fun dispatchKeyEvent(ev: KeyEvent?): Boolean {
        if (::saverBox.isInitialized && saverBox.visibility == View.VISIBLE) { resetIdle(); return true }
        resetIdle()
        return super.dispatchKeyEvent(ev)
    }

    override fun onCreate(s: Bundle?) {
        super.onCreate(s)
        window.decorView.systemUiVisibility = View.SYSTEM_UI_FLAG_FULLSCREEN or View.SYSTEM_UI_FLAG_HIDE_NAVIGATION or View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
        val root = FrameLayout(this)

        if (intent.getBooleanExtra("ISTV", false)) {
            val pv = PlayerView(this)
            root.addView(pv, FrameLayout.LayoutParams(-1, -1))
            player = ExoPlayer.Builder(this).build().also {
                pv.player = it
                it.setMediaItem(MediaItem.fromUri(intent.getStringExtra("URL") ?: ""))
                it.addListener(object : Player.Listener {
                    override fun onIsPlayingChanged(isPlaying: Boolean) {
                        if (isPlaying) {
                            handler.removeCallbacks(startSaver)
                            handler.removeCallbacks(rotatePoster)
                            saverBox.visibility = View.GONE
                        } else resetIdle()
                    }
                })
                it.prepare(); it.play()
            }
        } else {
            val w = WebView(this)
            root.addView(w, FrameLayout.LayoutParams(-1, -1))
            w.settings.apply {
                javaScriptEnabled = true
                domStorageEnabled = true
                mediaPlaybackRequiresUserGesture = false
                mixedContentMode = WebSettings.MIXED_CONTENT_ALWAYS_ALLOW
            }
            w.webChromeClient = WebChromeClient()
            w.webViewClient = WebViewClient()
            w.loadUrl("https://vidsrc.xyz" + intent.getIntExtra("ID", 0))
            resetIdle()
        }

        hudText = TextView(this).apply {
            setTextColor(Color.parseColor("#00E5FF"))
            setBackgroundColor(Color.parseColor("#990F111A"))
            textSize = 15f
            setPadding(24, 12, 24, 12)
        }
        root.addView(hudText, FrameLayout.LayoutParams(-2, -2, Gravity.TOP or Gravity.END).apply { setMargins(0, 24, 32, 0) })

        val title = intent.getStringExtra("TITLE") ?: ""
        val epg = intent.getStringExtra("EPG") ?: ""
        if (title.isNotEmpty()) {
            val info = TextView(this).apply {
                text = if (epg.isNotEmpty()) "$title — $epg" else title
                setTextColor(Color.WHITE)
                setBackgroundColor(Color.parseColor("#990F111A"))
                textSize = 14f
                setPadding(24, 12, 24, 12)
            }
            root.addView(info, FrameLayout.LayoutParams(-2, -2, Gravity.TOP or Gravity.START).apply { setMargins(32, 24, 0, 0) })
        }

        saverBox = FrameLayout(this).apply { setBackgroundColor(Color.BLACK); visibility = View.GONE }
        saverImg = ImageView(this).apply { scaleType = ImageView.ScaleType.CENTER_CROP }
        saverBox.addView(saverImg, FrameLayout.LayoutParams(-1, -1))
        saverBox.addView(View(this).apply { setBackgroundColor(Color.parseColor("#66000000")) }, FrameLayout.LayoutParams(-1, -1))
        saverTitle = TextView(this).apply { setTextColor(Color.WHITE); textSize = 24f; setPadding(40, 0, 40, 40) }
        saverBox.addView(saverTitle, FrameLayout.LayoutParams(-2, -2, Gravity.BOTTOM or Gravity.START))
        saverClock = TextView(this).apply { setTextColor(Color.parseColor("#00E5FF")); textSize = 26f; setPadding(40, 0, 40, 40) }
        saverBox.addView(saverClock, FrameLayout.LayoutParams(-2, -2, Gravity.BOTTOM or Gravity.END))
        root.addView(saverBox, FrameLayout.LayoutParams(-1, -1))

        setContentView(root)
        handler.post(clockTask)
        fetchWeather()
        fetchPosters()
    }

    private fun fetchWeather() {
        CoroutineScope(Dispatchers.IO).launch {
            try {
                val cw = JSONObject(OkHttpClient().newCall(Request.Builder().url("https://open-meteo.com").build()).execute().body?.string() ?: "{}").optJSONObject("current_weather")
                val temp = cw?.optDouble("temperature")
                if (temp != null) {
                    weatherStr = (if (temp > 0) "+" else "") + temp.toInt() + "°C"
                    withContext(Dispatchers.Main) { handler.post(clockTask) }
                }
            } catch (_: Exception) {}
        }
    }

    private fun fetchPosters() {
        CoroutineScope(Dispatchers.IO).launch {
            try {
                val arr = JSONObject(OkHttpClient().newCall(Request.Builder().url("https://themoviedb.org").build()).execute().body?.string() ?: "{}").optJSONArray("results") ?: return@launch
                for (i in 0 until arr.length()) {
                    val o = arr.getJSONObject(i)
                    val bp = o.optString("backdrop_path", "")
                    if (bp.isNotEmpty() && bp != "null") posters.add(Pair("https://tmdb.org" + bp, o.optString("title", "")))
                }
            } catch (_: Exception) {}
        }
    }

    override fun onDestroy() {
        super.onDestroy()
        handler.removeCallbacksAndMessages(null)
        player?.release()
    }
}
