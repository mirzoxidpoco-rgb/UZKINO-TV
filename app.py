import os, base64, urllib.request

d = lambda s: base64.b64decode(s).decode()
ns = d("aHR0cDovL3NjaGVtYXMuYW5kcm9pZC5jb20vYXBrL3Jlcy9hbmRyb2lk")
ap = d("aHR0cDovL3NjaGVtYXMuYW5kcm9pZC5jb20vYXBrL3Jlcw==").replace("/res", "/res-auto")
u1 = d("aHR0cHM6Ly9hcGkudGhlbW92aWVkYi5vcmcvMw==")
u2 = d("aHR0cHM6Ly9pbWFnZS50bWRiLm9yZy90L3AvdzUwMA==")
ub = d("aHR0cHM6Ly9pbWFnZS50bWRiLm9yZy90L3AvdzEyODA=")
u3 = d("aHR0cHM6Ly92aWRzcmMuY2MvdjIvZW1iZWQvbW92aWUv")
uw = d("aHR0cHM6Ly9hcGkub3Blbi1tZXRlby5jb20vdjEvZm9yZWNhc3Q/bGF0aXR1ZGU9MzkuNTAmbG9uZ2l0dWRlPTY0LjgwJmN1cnJlbnRfd2VhdGhlcj10cnVl")
jp = d("aHR0cHM6Ly90b3JhcGkudmVyY2VsLmFwcC9hcGkvc2VhcmNoL3RpdGxlL2FsbD9xdWVyeT0=")
ts = d("aHR0cDovLzEyNy4wLjAuMTo4MDkwL3N0cmVhbT9saW5rPQ==")
k = "235e9d68690d15fb7e663fff41f87b9d"

for p in ["app/src/main/java/com/uzkino/app", "app/src/main/res/layout", "app/src/main/res/drawable", "app/src/main/res/mipmap-anydpi-v26", "app/src/main/jniLibs/arm64-v8a", "app/src/main/jniLibs/armeabi-v7a"]:
    os.makedirs(p, exist_ok=True)

os.system('keytool -genkey -v -keystore uzkino.jks -storepass uzkino123 -alias uzkino -keypass uzkino123 -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=UzKino,O=UzKino,C=UZ" || true')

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
        targetSdk 28
        versionCode 3
        versionName "3.0"
        ndk { abiFilters 'armeabi-v7a', 'arm64-v8a', 'x86', 'x86_64' }
    }
    signingConfigs {
        release {
            storeFile file("../uzkino.jks")
            storePassword "uzkino123"
            keyAlias "uzkino"
            keyPassword "uzkino123"
        }
    }
    buildTypes {
        debug { signingConfig signingConfigs.release }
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
open("app/src/main/res/drawable/tv_banner.xml","w").write(f'<?xml version="1.0" encoding="utf-8"?><shape xmlns:android="{ns}"><solid android:color="#0B0E17"/><size android:width="320dp" android:height="180dp"/></shape>')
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

