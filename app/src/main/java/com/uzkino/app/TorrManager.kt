package com.uzkino.app
import android.content.Context
import java.io.File

object TorrManager {
    private var proc: Process? = null
    fun start(ctx: Context) {
        if (proc != null) return
        try {
            val bin = File(ctx.applicationInfo.nativeLibraryDir, "libtorrserver.so")
            if (bin.exists() && bin.length() > 1000) {
                val db = File(ctx.filesDir, "ts").apply { mkdirs() }
                proc = ProcessBuilder(bin.absolutePath, "-p", "8090", "-d", db.absolutePath).start()
            }
        } catch (_: Exception) {}
    }
}
