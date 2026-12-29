import os, base64, urllib.request

d = lambda s: base64.b64decode(s).decode()
ns = d("aHR0cDovL3NjaGVtYXMuYW5kcm9pZC5jb20vYXBrL3Jlcy9hbmRyb2lk")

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

open("app/src/main/res/layout/activity_main.xml","w").write(f'''<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="{ns}" android:layout_width="match_parent" android:layout_height="match_parent" android:orientation="vertical" android:background="#0B0E17" android:padding="14dp">
    <LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content" android:orientation="horizontal" android:gravity="center_vertical" android:paddingBottom="12dp">
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="UZKINO" android:fontFamily="sans-serif-black" android:textColor="#00E5FF" android:textSize="22sp" android:letterSpacing="0.08" android:paddingEnd="14dp"/>
        <HorizontalScrollView android:layout_width="0dp" android:layout_height="wrap_content" android:layout_weight="1" android:scrollbars="none">
            <LinearLayout android:layout_width="wrap_content" android:layout_height="wrap_content" android:orientation="horizontal">
                <TextView android:id="@+id/tabMovies" android:layout_width="wrap_content" android:layout_height="38dp" android:background="@drawable/nav_bg" android:fontFamily="sans-serif-medium" android:gravity="center" android:paddingHorizontal="16dp" android:text="Фильмлар" android:textColor="#FFFFFF" android:textSize="14sp" android:focusable="true" android:clickable="true"/>
                <TextView android:id="@+id/tabSeries" android:layout_width="wrap_content" android:layout_height="38dp" android:layout_marginStart="8dp" android:background="@drawable/nav_bg" android:fontFamily="sans-serif-medium" android:gravity="center" android:paddingHorizontal="16dp" android:text="Сериаллар" android:textColor="#FFFFFF" android:textSize="14sp" android:focusable="true" android:clickable="true"/>
                <TextView android:id="@+id/tabCartoons" android:layout_width="wrap_content" android:layout_height="38dp" android:layout_marginStart="8dp" android:background="@drawable/nav_bg" android:fontFamily="sans-serif-medium" android:gravity="center" android:paddingHorizontal="16dp" android:text="Мультфильм" android:textColor="#FFFFFF" android:textSize="14sp" android:focusable="true" android:clickable="true"/>
                <TextView android:id="@+id/tabIptv" android:layout_width="wrap_content" android:layout_height="38dp" android:layout_marginStart="8dp" android:background="@drawable/nav_bg" android:fontFamily="sans-serif-medium" android:gravity="center" android:paddingHorizontal="16dp" android:text="IPTV" android:textColor="#FFFFFF" android:textSize="14sp" android:focusable="true" android:clickable="true"/>
                <TextView android:id="@+id/btnSearch" android:layout_width="wrap_content" android:layout_height="38dp" android:layout_marginStart="8dp" android:background="@drawable/nav_bg" android:fontFamily="sans-serif-medium" android:gravity="center" android:paddingHorizontal="14dp" android:text="🔍" android:textColor="#FFFFFF" android:textSize="15sp" android:focusable="true" android:clickable="true"/>
                <TextView android:id="@+id/btnSettings" android:layout_width="wrap_content" android:layout_height="38dp" android:layout_marginStart="8dp" android:background="@drawable/nav_bg" android:fontFamily="sans-serif-medium" android:gravity="center" android:paddingHorizontal="14dp" android:text="⚙️" android:textColor="#FFFFFF" android:textSize="15sp" android:focusable="true" android:clickable="true"/>
            </LinearLayout>
        </HorizontalScrollView>
    </LinearLayout>
    <androidx.recyclerview.widget.RecyclerView android:id="@+id/recyclerView" android:layout_width="match_parent" android:layout_height="match_parent" android:clipToPadding="false"/>
</LinearLayout>''')

open("app/src/main/res/layout/item_movie.xml","w").write(f'''<?xml version="1.0" encoding="utf-8"?>
