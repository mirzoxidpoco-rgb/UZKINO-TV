import os, base64, urllib.request

d = lambda s: base64.b64decode(s).decode()
ns = d("aHR0cDovL3NjaGVtYXMuYW5kcm9pZC5jb20vYXBrL3Jlcy9hbmRyb2lk")
ap = d("aHR0cDovL3NjaGVtYXMuYW5kcm9pZC5jb20vYXBrL3Jlcw==").replace("/res","/res-auto")
u1 = d("aHR0cHM6Ly9hcGkudGhlbW92aWVkYi5vcmcvMw==")
u2 = d("aHR0cHM6Ly9pbWFnZS50bWRiLm9yZy90L3AvdzUwMA==")
ub = d("aHR0cHM6Ly9pbWFnZS50bWRiLm9yZy90L3AvdzEyODA=")
u3 = d("aHR0cHM6Ly92aWRzcmMuY2MvdjIvZW1iZWQvbW92aWUv")
uw = d("aHR0cHM6Ly9hcGkub3Blbi1tZXRlby5jb20vdjEvZm9yZWNhc3Q/bGF0aXR1ZGU9MzkuNTAmbG9uZ2l0dWRlPTY0LjgwJmN1cnJlbnRfd2VhdGhlcj10cnVl")
jp = d("aHR0cHM6Ly90b3JhcGkudmVyY2VsLmFwcC9hcGkvc2VhcmNoL3RpdGxlL2FsbD9xdWVyeT0=")
ts = d("aHR0cDovLzEyNy4wLjAuMTo4MDkwL3N0cmVhbT9saW5rPQ==")
k = "235e9d68690d15fb7e663fff41f87b9d"

for p in ["app/src/main/java/com/uzkino/app","app/src/main/res/layout","app/src/main/res/drawable","app/src/main/res/mipmap-anydpi-v26","app/src/main/jniLibs/arm64-v8a","app/src/main/jniLibs/armeabi-v7a"]: os.makedirs(p, exist_ok=True)
try:
    urllib.request.urlretrieve("https://github.com","app/src/main/jniLibs/arm64-v8a/libtorrserver.so")
    urllib.request.urlretrieve("https://github.com","app/src/main/jniLibs/armeabi-v7a/libtorrserver.so")
except: pass

open("settings.gradle","w").write('pluginManagement{repositories{google();mavenCentral();gradlePluginPortal()}}\ndependencyResolutionManagement{repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS);repositories{google();mavenCentral()}}\nrootProject.name="UzKino"\ninclude ":app"\n')
open("build.gradle","w").write('plugins{id "com.android.application" version "8.2.2" apply false;id "org.jetbrains.kotlin.android" version "1.9.22" apply false}\n')
open("gradle.properties","w").write('org.gradle.jvmargs=-Xmx2048m\nandroid.useAndroidX=true\n')
open("app/build.gradle","w").write('plugins{id "com.android.application";id "org.jetbrains.kotlin.android"}\nandroid{namespace "com.uzkino.app";compileSdk 34;defaultConfig{applicationId "com.uzkino.app";minSdk 21;targetSdk 34;versionCode 2;versionName "2.0";ndk{abiFilters "armeabi-v7a","arm64-v8a","x86","x86_64"}};packagingOptions{jniLibs{useLegacyPackaging=true}};compileOptions{sourceCompatibility JavaVersion.VERSION_1_8;targetCompatibility JavaVersion.VERSION_1_8};kotlinOptions{jvmTarget="1.8"}}\ndependencies{implementation "androidx.core:core-ktx:1.12.0";implementation "androidx.appcompat:appcompat:1.6.1";implementation "androidx.cardview:cardview:1.0.0";implementation "androidx.recyclerview:recyclerview:1.3.2";implementation "com.github.bumptech.glide:glide:4.16.0";implementation "com.squareup.okhttp3:okhttp:4.12.0";implementation "org.jetbrains.kotlinx:kotlinx-coroutines-android:1.7.3";implementation "androidx.media3:media3-exoplayer:1.2.1";implementation "androidx.media3:media3-exoplayer-hls:1.2.1";implementation "androidx.media3:media3-ui:1.2.1"}\n')
open("app/src/main/res/drawable/ic_uzkino.xml","w").write(f'<?xml version="1.0" encoding="utf-8"?><vector xmlns:android="{ns}" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108"><path android:fillColor="#0B0E17" android:pathData="M0,0h108v108h-108z"/><path android:fillColor="#00E5FF" android:pathData="M34,32 L42,32 L42,58 C42,66 47,70 54,70 C61,70 66,66 66,58 L66,32 L74,32 L74,58 C74,71 66,78 54,78 C42,78 34,71 34,58 Z"/><path android:fillColor="#00E5FF" android:pathData="M49,42 L63,50 L49,58 Z"/></vector>')
open("app/src/main/res/drawable/tv_banner.xml","w").write(f'<?xml version="1.0" encoding="utf-8"?><layer-list xmlns:android="{ns}"><item><shape><solid android:color="#0B0E17"/></shape></item><item android:drawable="@drawable/ic_uzkino" android:gravity="center"/></layer-list>')
open("app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml","w").write(f'<?xml version="1.0" encoding="utf-8"?><adaptive-icon xmlns:android="{ns}"><background android:drawable="@drawable/ic_uzkino"/><foreground android:drawable="@drawable/ic_uzkino"/></adaptive-icon>')
open("app/src/main/AndroidManifest.xml","w").write(f'<?xml version="1.0" encoding="utf-8"?><manifest xmlns:android="{ns}"><uses-permission android:name="android.permission.INTERNET"/><uses-feature android:name="android.software.leanback" android:required="false"/><uses-feature android:name="android.hardware.touchscreen" android:required="false"/><application android:label="UzKino" android:icon="@mipmap/ic_launcher" android:banner="@drawable/tv_banner" android:extractNativeLibs="true" android:theme="@style/Theme.AppCompat.NoActionBar" android:usesCleartextTraffic="true"><activity android:name=".MainActivity" android:exported="true" android:configChanges="orientation|screenSize|keyboardHidden"><intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/><category android:name="android.intent.category.LEANBACK_LAUNCHER"/></intent-filter></activity><activity android:name=".PlayerActivity" android:exported="false" android:screenOrientation="sensorLandscape" android:configChanges="orientation|screenSize|keyboardHidden"/></application></manifest>')
open("app/src/main/res/drawable/nav_bg.xml","w").write(f'<?xml version="1.0" encoding="utf-8"?><selector xmlns:android="{ns}"><item android:state_focused="true"><shape><solid android:color="#1E293B"/><stroke android:width="2dp" android:color="#00E5FF"/><corners android:radius="20dp"/></shape></item><item android:state_selected="true"><shape><solid android:color="#00E5FF"/><corners android:radius="20dp"/></shape></item><item><shape><solid android:color="#151B2B"/><corners android:radius="20dp"/></shape></item></selector>')
open("app/src/main/res/drawable/card_bg.xml","w").write(f'<?xml version="1.0" encoding="utf-8"?><selector xmlns:android="{ns}"><item android:state_focused="true"><shape><solid android:color="#1E293B"/><stroke android:width="3dp" android:color="#00E5FF"/><corners android:radius="16dp"/></shape></item><item><shape><solid android:color="#131826"/><corners android:radius="16dp"/></shape></item></selector>')
open("app/src/main/res/drawable/badge_bg.xml","w").write(f'<?xml version="1.0" encoding="utf-8"?><shape xmlns:android="{ns}"><solid android:color="#CC0B0E17"/><corners android:radius="8dp"/></shape>')
open("app/src/main/res/layout/activity_main.xml","w").write(f'<?xml version="1.0" encoding="utf-8"?><LinearLayout xmlns:android="{ns}" android:layout_width="match_parent" android:layout_height="match_parent" android:orientation="vertical" android:background="#0B0E17" android:padding="14dp"><LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content" android:orientation="horizontal" android:gravity="center_vertical" android:paddingBottom="12dp"><TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="UZKINO" android:fontFamily="sans-serif-black" android:textColor="#00E5FF" android:textSize="22sp" android:letterSpacing="0.08" android:paddingEnd="14dp"/><HorizontalScrollView android:layout_width="0dp" android:layout_height="wrap_content" android:layout_weight="1" android:scrollbars="none"><LinearLayout android:layout_width="wrap_content" android:layout_height="wrap_content" android:orientation="horizontal"><TextView android:id="@+id/tabMovies" android:layout_width="wrap_content" android:layout_height="38dp" android:background="@drawable/nav_bg" android:fontFamily="sans-serif-medium" android:gravity="center" android:paddingHorizontal="16dp" android:text="Фильмлар" android:textColor="#FFFFFF" android:textSize="14sp" android:focusable="true" android:clickable="true"/><TextView android:id="@+id/tabSeries" android:layout_width="wrap_content" android:layout_height="38dp" android:layout_marginStart="8dp" android:background="@drawable/nav_bg" android:fontFamily="sans-serif-medium" android:gravity="center" android:paddingHorizontal="16dp" android:text="Сериаллар" android:textColor="#FFFFFF" android:textSize="14sp" android:focusable="true" android:clickable="true"/><TextView android:id="@+id/tabCartoons" android:layout_width="wrap_content" android:layout_height="38dp" android:layout_marginStart="8dp" android:background="@drawable/nav_bg" android:fontFamily="sans-serif-medium" android:gravity="center" android:paddingHorizontal="16dp" android:text="Мультфильм" android:textColor="#FFFFFF" android:textSize="14sp" android:focusable="true" android:clickable="true"/><TextView android:id="@+id/tabIptv" android:layout_width="wrap_content" android:layout_height="38dp" android:layout_marginStart="8dp" android:background="@drawable/nav_bg" android:fontFamily="sans-serif-medium" android:gravity="center" android:paddingHorizontal="16dp" android:text="IPTV" android:textColor="#FFFFFF" android:textSize="14sp" android:focusable="true" android:clickable="true"/><TextView android:id="@+id/btnSearch" android:layout_width="wrap_content" android:layout_height="38dp" android:layout_marginStart="8dp" android:background="@drawable/nav_bg" android:fontFamily="sans-serif-medium" android:gravity="center" android:paddingHorizontal="14dp" android:text="🔍" android:textColor="#FFFFFF" android:textSize="15sp" android:focusable="true" android:clickable="true"/><TextView android:id="@+id/btnSettings" android:layout_width="wrap_content" android:layout_height="38dp" android:layout_marginStart="8dp" android:background="@drawable/nav_bg" android:fontFamily="sans-serif-medium" android:gravity="center" android:paddingHorizontal="14dp" android:text="⚙️" android:textColor="#FFFFFF" android:textSize="15sp" android:focusable="true" android:clickable="true"/></LinearLayout></HorizontalScrollView></LinearLayout><androidx.recyclerview.widget.RecyclerView android:id="@+id/recyclerView" android:layout_width="match_parent" android:layout_height="match_parent" android:clipToPadding="false"/></LinearLayout>')
open("app/src/main/java/com/uzkino/app/PlayerActivity.kt","w").write('''package com.uzkino.app
import android.graphics.Color
import android.os.*
import android.view.*
import android.webkit.*
import android.widget.*
import androidx.appcompat.app.AppCompatActivity
import androidx.media3.common.MediaItem
import androidx.media3.common.Player
import androidx.media3.exoplayer.ExoPlayer
import androidx.media3.ui.PlayerView
import com.bumptech.glide.Glide
import kotlinx.coroutines.*
import okhttp3.*
import org.json.JSONObject
import java.text.SimpleDateFormat
import java.util.*

class PlayerActivity:AppCompatActivity(){
  private var pl:ExoPlayer?=null; private val hd=Handler(Looper.getMainLooper()); private lateinit var hud:TextView
  private lateinit var sb:FrameLayout; private lateinit var si:ImageView; private lateinit var st:TextView; private lateinit var sc:TextView
  private var ws=""; private val ps=mutableListOf<Pair<String,String>>(); private var ix=0
  private val ct=object:Runnable{override fun run(){val t=SimpleDateFormat("HH:mm",Locale.getDefault()).format(Date());val s=if(ws.isNotEmpty())"$ws  |  $t"else t;hud.text=s;if(::sc.isInitialized)sc.text=s;hd.postDelayed(this,10000)}}
  private val ss=Runnable{if(ps.isNotEmpty()){sb.visibility=View.VISIBLE;hd.post(rt)}}
  private val rt=object:Runnable{override fun run(){if(sb.visibility==View.VISIBLE&&ps.isNotEmpty()){val it=ps[ix++%ps.size];Glide.with(this@PlayerActivity).load(it.first).into(si);st.text=it.second;hd.postDelayed(this,8000)}}}
  private fun rst(){hd.removeCallbacks(ss);hd.removeCallbacks(rt);if(::sb.isInitialized)sb.visibility=View.GONE;hd.postDelayed(ss,300000L)}
  override fun dispatchTouchEvent(e:MotionEvent?):Boolean{if(::sb.isInitialized&&sb.visibility==View.VISIBLE){rst();return true};rst();return super.dispatchTouchEvent(e)}
  override fun dispatchKeyEvent(e:KeyEvent?):Boolean{if(::sb.isInitialized&&sb.visibility==View.VISIBLE){rst();return true};rst();return super.dispatchKeyEvent(e)}
  override fun onCreate(b:Bundle?){
    super.onCreate(b); window.decorView.systemUiVisibility=View.SYSTEM_UI_FLAG_FULLSCREEN or View.SYSTEM_UI_FLAG_HIDE_NAVIGATION or View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
    val r=FrameLayout(this)
    if(intent.getBooleanExtra("ISTV",false)){
      val pv=PlayerView(this);r.addView(pv,FrameLayout.LayoutParams(-1,-1))
      pl=ExoPlayer.Builder(this).build().also{pv.player=it;it.setMediaItem(MediaItem.fromUri(intent.getStringExtra("URL")?:""));it.addListener(object:Player.Listener{override fun onIsPlayingChanged(p:Boolean){if(p){hd.removeCallbacks(ss);hd.removeCallbacks(rt);sb.visibility=View.GONE}else rst()}});it.prepare();it.play()}
    }else{
      val w=WebView(this);r.addView(w,FrameLayout.LayoutParams(-1,-1))
      w.settings.apply{javaScriptEnabled=true;domStorageEnabled=true;mediaPlaybackRequiresUserGesture=false;mixedContentMode=WebSettings.MIXED_CONTENT_ALWAYS_ALLOW}
      w.webChromeClient=WebChromeClient();w.webViewClient=WebViewClient();w.loadUrl(Config.U3+intent.getIntExtra("ID",0));rst()
    }
    hud=TextView(this).apply{setTextColor(Color.parseColor("#00E5FF"));setBackgroundColor(Color.parseColor("#990B0E17"));textSize=15f;setPadding(24,12,24,12)}
    r.addView(hud,FrameLayout.LayoutParams(-2,-2,Gravity.TOP or Gravity.END).apply{setMargins(0,24,32,0)})
    val tt=intent.getStringExtra("TITLE")?:""
    if(tt.isNotEmpty()){val inf=TextView(this).apply{text=tt;setTextColor(Color.WHITE);setBackgroundColor(Color.parseColor("#990B0E17"));textSize=14f;setPadding(24,12,24,12)};r.addView(inf,FrameLayout.LayoutParams(-2,-2,Gravity.TOP or Gravity.START).apply{setMargins(32,24,0,0)})}
    sb=FrameLayout(this).apply{setBackgroundColor(Color.BLACK);visibility=View.GONE};si=ImageView(this).apply{scaleType=ImageView.ScaleType.CENTER_CROP};sb.addView(si,FrameLayout.LayoutParams(-1,-1));sb.addView(View(this).apply{setBackgroundColor(Color.parseColor("#66000000"))},FrameLayout.LayoutParams(-1,-1))
    st=TextView(this).apply{setTextColor(Color.WHITE);textSize=24f;setPadding(40,0,40,40)};sb.addView(st,FrameLayout.LayoutParams(-2,-2,Gravity.BOTTOM or Gravity.START))
    sc=TextView(this).apply{setTextColor(Color.parseColor("#00E5FF"));textSize=26f;setPadding(40,0,40,40)};sb.addView(sc,FrameLayout.LayoutParams(-2,-2,Gravity.BOTTOM or Gravity.END))
    r.addView(sb,FrameLayout.LayoutParams(-1,-1));setContentView(r);hd.post(ct)
    CoroutineScope(Dispatchers.IO).launch{try{val cw=JSONObject(OkHttpClient().newCall(Request.Builder().url(Config.UW).build()).execute().body?.string()?:"{}").optJSONObject("current_weather");val tp=cw?.optDouble("temperature");if(tp!=null){ws=(if(tp>0)"+"else"")+tp.toInt()+"°C";withContext(Dispatchers.Main){hd.post(ct)}}}catch(_:Exception){}}
    CoroutineScope(Dispatchers.IO).launch{try{val a=JSONObject(OkHttpClient().newCall(Request.Builder().url("${Config.U1}/trending/movie/week?api_key=${Config.KEY}&language=ru-RU").build()).execute().body?.string()?:"{}").optJSONArray("results")?:return@launch;for(i in 0 until a.length()){val o=a.getJSONObject(i);val bp=o.optString("backdrop_path","");if(bp.isNotEmpty()&&bp!="null")ps.add(Pair(Config.UB+bp,o.optString("title","")))}}catch(_:Exception){}}
  }
  override fun onDestroy(){super.onDestroy();hd.removeCallbacksAndMessages(null);pl?.release()}
}''')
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
import java.net.URLEncoder
import java.util.*

data class MediaItem(val id:Int,val title:String,val sub:String,val rating:String,val img:String,val streamUrl:String,val type:String)

class MainActivity:AppCompatActivity(){
  private val allItems=mutableListOf<MediaItem>()
  private val shownItems=mutableListOf<MediaItem>()
  private lateinit var adapter:MediaAdapter
  private var isUz=true; private var curTab="movie"
  private lateinit var tM:TextView; private lateinit var tS:TextView; private lateinit var tC:TextView; private lateinit var tI:TextView

  private val pickFile=registerForActivityResult(ActivityResultContracts.GetContent()){uri:Uri?->
    uri?.let{try{val t=contentResolver.openInputStream(it)?.bufferedReader()?.readText()?:"";if(t.isNotEmpty()){getSharedPreferences("uzkino",MODE_PRIVATE).edit().putString("m3u",t).apply();if(curTab=="iptv")parseM3u(t)}}catch(_:Exception){}}
  }

  override fun onCreate(s:Bundle?){
    super.onCreate(s); TorrManager.start(this); setContentView(R.layout.activity_main)
    isUz=getSharedPreferences("uzkino",MODE_PRIVATE).getBoolean("uz",true)
    val rv=findViewById<RecyclerView>(R.id.recyclerView)
    rv.layoutManager=GridLayoutManager(this,if(resources.configuration.orientation==Configuration.ORIENTATION_LANDSCAPE)5 else 2)
    adapter=MediaAdapter(shownItems){it->if(it.type=="iptv")openP(it.id,it.title,it.streamUrl,true)else searchT(it)}
    rv.adapter=adapter
    tM=findViewById(R.id.tabMovies); tS=findViewById(R.id.tabSeries); tC=findViewById(R.id.tabCartoons); tI=findViewById(R.id.tabIptv)
    tM.setOnClickListener{sel("movie")}; tS.setOnClickListener{sel("tv")}; tC.setOnClickListener{sel("cartoon")}; tI.setOnClickListener{sel("iptv")}
    findViewById<TextView>(R.id.btnSearch).setOnClickListener{askSearch()}
    findViewById<TextView>(R.id.btnSettings).setOnClickListener{askSettings()}
    updLang(); sel("movie")
  }
  private fun updLang(){tM.text=if(isUz)"Фильмлар"else"Фильмы";tS.text=if(isUz)"Сериаллар"else"Сериалы";tC.text=if(isUz)"Мультфильм"else"Мультфильмы"}
  private fun sel(t:String){
    curTab=t
    listOf(tM to "movie",tS to "tv",tC to "cartoon",tI to "iptv").forEach{(v,k)->v.isSelected=(k==t);v.setTextColor(if(k==t)0xFF0B0E17.toInt()else 0xFFFFFFFF.toInt())}
    if(t=="iptv"){val sv=getSharedPreferences("uzkino",MODE_PRIVATE).getString("m3u","")?:"";if(sv.isNotEmpty())parseM3u(sv)else askSettings()}
    else load(t,"")
  }
  private fun askSearch(){
    val inp=EditText(this); AlertDialog.Builder(this).setTitle(if(isUz)"Қидирув"else"Поиск").setView(inp).setPositiveButton("OK"){_,_->
      val q=inp.text.toString().trim()
      if(curTab=="iptv"){shownItems.clear();shownItems.addAll(if(q.isEmpty())allItems else allItems.filter{it.title.contains(q,true)});adapter.notifyDataSetChanged()}
      else load(curTab,q)
    }.show()
  }
  private fun askSettings(){
    val o=if(isUz)arrayOf("🌐 Тил: Ўзбек / Рус","📺 IPTV: M3U URL","📁 IPTV: M3U Файл")else arrayOf("🌐 Язык: Рус / Узб","📺 IPTV: M3U URL","📁 IPTV: M3U Файл")
    AlertDialog.Builder(this).setTitle(if(isUz)"Созламалар"else"Настройки").setItems(o){_,w->
      if(w==0){isUz=!isUz;getSharedPreferences("uzkino",MODE_PRIVATE).edit().putBoolean("uz",isUz).apply();updLang();sel(curTab)}
      else if(w==1){val inp=EditText(this);AlertDialog.Builder(this).setTitle("URL").setView(inp).setPositiveButton("OK"){_,_->dlM3u(inp.text.toString().trim())}.show()}
      else pickFile.launch("*/*")
    }.show()
  }
  private fun openP(id:Int,t:String,u:String,tv:Boolean){startActivity(Intent(this,PlayerActivity::class.java).putExtra("ID",id).putExtra("TITLE",t).putExtra("URL",u).putExtra("ISTV",tv))}
  private fun searchT(it:MediaItem){
    Toast.makeText(this,"...",Toast.LENGTH_SHORT).show()
    CoroutineScope(Dispatchers.IO).launch{
      val ts=mutableListOf("▶ Онлайн плеер"); val ms=mutableListOf("")
      try{
        val obj=JSONObject(OkHttpClient().newCall(Request.Builder().url(Config.JP+URLEncoder.encode(it.title,"UTF-8")).build()).execute().body?.string()?:"{}")
        val ks=obj.keys(); while(ks.hasNext()){val a=obj.optJSONArray(ks.next())?:continue;for(i in 0 until minOf(a.length(),8)){val o=a.getJSONObject(i);val m=o.optString("Magnet","");if(m.startsWith("magnet:")){ts.add("[${o.optString("Seeds","0")}▲] ${o.optString("Name","")}");ms.add(m)}}}
      }catch(_:Exception){}
      withContext(Dispatchers.Main){AlertDialog.Builder(this@MainActivity).setTitle(it.title).setItems(ts.toTypedArray()){_,w->if(w==0)openP(it.id,it.title,"",false)else openP(it.id,it.title,Config.TS+URLEncoder.encode(ms[w],"UTF-8")+"&index=1&play",true)}.show()}
    }
  }
  private fun dlM3u(u:String){CoroutineScope(Dispatchers.IO).launch{try{val t=OkHttpClient().newCall(Request.Builder().url(u).build()).execute().body?.string()?:"";if(t.isNotEmpty()){getSharedPreferences("uzkino",MODE_PRIVATE).edit().putString("m3u",t).apply();withContext(Dispatchers.Main){if(curTab=="iptv")parseM3u(t)}}}catch(_:Exception){}}}
  private fun parseM3u(t:String){
    val l=mutableListOf<MediaItem>();var n="TV"
    for(ln in t.lines()){val s=ln.trim();if(s.startsWith("#EXTINF:"))n=s.substringAfterLast(",").trim()else if(s.startsWith("http")){l.add(MediaItem(0,n,"LIVE TV","LIVE","",s,"iptv"));n="TV"}}
    allItems.clear();allItems.addAll(l);shownItems.clear();shownItems.addAll(l);adapter.notifyDataSetChanged()
  }
  private fun load(tp:String,q:String){
    val lg=if(isUz)"uz-UZ"else"ru-RU"
    val u=when{q.isNotEmpty()&&tp=="tv"->"${Config.U1}/search/tv?api_key=${Config.KEY}&language=$lg&query="+URLEncoder.encode(q,"UTF-8");q.isNotEmpty()->"${Config.U1}/search/movie?api_key=${Config.KEY}&language=$lg&query="+URLEncoder.encode(q,"UTF-8");tp=="tv"->"${Config.U1}/trending/tv/week?api_key=${Config.KEY}&language=$lg";tp=="cartoon"->"${Config.U1}/discover/movie?api_key=${Config.KEY}&language=$lg&with_genres=16&sort_by=popularity.desc";else->"${Config.U1}/trending/movie/week?api_key=${Config.KEY}&language=$lg"}
    CoroutineScope(Dispatchers.IO).launch{
      try{
        val a=JSONObject(OkHttpClient().newCall(Request.Builder().url(u).build()).execute().body?.string()?:"{}").optJSONArray("results")?:return@launch
        val l=mutableListOf<MediaItem>()
        for(i in 0 until a.length()){val o=a.getJSONObject(i);val p=o.optString("poster_path","");val tt=o.optString("title",o.optString("name",""));val dt=o.optString("release_date",o.optString("first_air_date",""));val v=String.format(Locale.US,"%.1f",o.optDouble("vote_average",0.0));if(p.isNotEmpty()&&p!="null")l.add(MediaItem(o.getInt("id"),tt,if(dt.length>=4)dt.substring(0,4)else"","★ $v",Config.U2+p,"",tp))}
        withContext(Dispatchers.Main){allItems.clear();allItems.addAll(l);shownItems.clear();shownItems.addAll(l);adapter.notifyDataSetChanged()}
      }catch(_:Exception){}
    }
  }
}
class MediaAdapter(private val l:List<MediaItem>,private val c:(MediaItem)->Unit):RecyclerView.Adapter<MediaAdapter.VH>(){
  class VH(v:View):RecyclerView.ViewHolder(v){val p:ImageView=v.findViewById(R.id.posterImage);val r:TextView=v.findViewById(R.id.ratingBadge);val t:TextView=v.findViewById(R.id.titleText);val y:TextView=v.findViewById(R.id.yearText)}
  override fun onCreateViewHolder(p:ViewGroup,t:Int)=VH(LayoutInflater.from(p.context).inflate(R.layout.item_movie,p,false))
  override fun onBindViewHolder(h:VH,i:Int){val m=l[i];h.t.text=m.title;h.y.text=m.sub;h.r.text=m.rating;if(m.img.isNotEmpty())Glide.with(h.itemView).load(m.img).into(h.p)else h.p.setImageResource(R.drawable.ic_uzkino);h.itemView.setOnFocusChangeListener{v,f->v.animate().scaleX(if(f)1.06f else 1f).scaleY(if(f)1.06f else 1f).setDuration(150).start()};h.itemView.setOnClickListener{c(m)}}
  override fun getItemCount()=l.size
}''')
open("app/src/main/java/com/uzkino/app/Config.kt","w").write(f'package com.uzkino.app\nobject Config{{const val KEY="{k}";const val U1="{u1}";const val U2="{u2}";const val UB="{ub}";const val U3="{u3}";const val UW="{uw}";const val JP="{jp}";const val TS="{ts}"}}')
open("app/src/main/res/layout/item_movie.xml","w").write(f'<LinearLayout xmlns:android="{ns}" xmlns:app="{ap}" android:layout_width="match_parent" android:layout_height="wrap_content" android:orientation="vertical" android:background="@drawable/card_bg" android:padding="6dp" android:layout_margin="6dp" android:focusable="true" android:clickable="true"><androidx.cardview.widget.CardView android:layout_width="match_parent" android:layout_height="210dp" app:cardCornerRadius="12dp" app:cardBackgroundColor="#1E293B" app:cardElevation="0dp"><FrameLayout android:layout_width="match_parent" android:layout_height="match_parent"><ImageView android:id="@+id/posterImage" android:layout_width="match_parent" android:layout_height="match_parent" android:scaleType="centerCrop"/><TextView android:id="@+id/ratingBadge" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_gravity="top|end" android:layout_margin="6dp" android:background="@drawable/badge_bg" android:paddingHorizontal="6dp" android:paddingVertical="2dp" android:textColor="#FFD700" android:textSize="11sp" android:textStyle="bold"/></FrameLayout></androidx.cardview.widget.CardView><TextView android:id="@+id/titleText" android:layout_width="match_parent" android:layout_height="wrap_content" android:fontFamily="sans-serif-medium" android:textColor="#FFFFFF" android:textSize="14sp" android:maxLines="1" android:ellipsize="end" android:paddingTop="6dp" android:paddingHorizontal="2dp"/><TextView android:id="@+id/yearText" android:layout_width="match_parent" android:layout_height="wrap_content" android:fontFamily="sans-serif" android:textColor="#00E5FF" android:textSize="12sp" android:maxLines="1" android:ellipsize="end" android:paddingHorizontal="2dp"/></LinearLayout>')
for f in ["MainActivity.kt","PlayerActivity.kt"]:
    p="app/src/main/java/com/uzkino/app/"+f; open(p,"w").write(open(p).read().replace('""','"\\"').replace('"""','""'))
