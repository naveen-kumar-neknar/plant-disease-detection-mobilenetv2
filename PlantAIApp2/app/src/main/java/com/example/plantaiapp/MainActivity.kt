//
//package com.example.plantaiapp
//
//import android.app.Activity
//import android.content.Intent
//import android.net.Uri
//import android.os.Bundle
//import android.webkit.*
//import androidx.activity.ComponentActivity
//import androidx.activity.result.contract.ActivityResultContracts
//
//class MainActivity : ComponentActivity() {
//
//    private lateinit var webView: WebView
//    private var filePathCallback: ValueCallback<Array<Uri>>? = null
//
//    private val fileChooserLauncher =
//        registerForActivityResult(ActivityResultContracts.StartActivityForResult()) { result ->
//            if (filePathCallback != null) {
//                val uris = if (result.resultCode == Activity.RESULT_OK && result.data != null) {
//                    arrayOf(result.data!!.data!!)
//                } else null
//
//                filePathCallback?.onReceiveValue(uris)
//                filePathCallback = null
//            }
//        }
//
//    override fun onCreate(savedInstanceState: Bundle?) {
//        super.onCreate(savedInstanceState)
//
//        webView = WebView(this)
//        setContentView(webView)
//
//        val settings = webView.settings
//        settings.javaScriptEnabled = true
//        settings.domStorageEnabled = true
//        settings.allowFileAccess = true
//        settings.allowContentAccess = true
//        settings.loadsImagesAutomatically = true
//
//        webView.webViewClient = WebViewClient()
//
//        webView.webChromeClient = object : WebChromeClient() {
//            override fun onShowFileChooser(
//                webView: WebView?,
//                filePathCallback: ValueCallback<Array<Uri>>?,
//                fileChooserParams: FileChooserParams?
//            ): Boolean {
//
//                this@MainActivity.filePathCallback = filePathCallback
//
//                val intent = Intent(Intent.ACTION_GET_CONTENT)
//                intent.type = "image/*"
//                intent.addCategory(Intent.CATEGORY_OPENABLE)
//
//                fileChooserLauncher.launch(Intent.createChooser(intent, "Select Image"))
//
//                return true
//            }
//        }
//
//        webView.loadUrl("https://bogged-jab-unmatched.ngrok-free.dev")
//    }
//}

//package com.example.plantaiapp
//
//import android.app.Activity
//import android.content.Intent
//import android.net.Uri
//import android.os.Bundle
//import android.provider.MediaStore
//import android.webkit.*
//import androidx.activity.ComponentActivity
//import androidx.activity.result.contract.ActivityResultContracts
//import java.io.File
//import java.io.IOException
//
//class MainActivity : ComponentActivity() {
//
//    private lateinit var webView: WebView
//    private var filePathCallback: ValueCallback<Array<Uri>>? = null
//    private var cameraPhotoPath: Uri? = null
//
//    private val fileChooserLauncher =
//        registerForActivityResult(ActivityResultContracts.StartActivityForResult()) { result ->
//            val uris = if (result.resultCode == Activity.RESULT_OK && result.data != null) {
//                // Handle result from gallery
//                val data = result.data?.data
//                if (data != null) arrayOf(data) else null
//            } else if (result.resultCode == Activity.RESULT_OK && cameraPhotoPath != null) {
//                // Handle result from camera
//                arrayOf(cameraPhotoPath!!)
//            } else null
//
//            filePathCallback?.onReceiveValue(uris)
//            filePathCallback = null
//        }
//
//    override fun onCreate(savedInstanceState: Bundle?) {
//        super.onCreate(savedInstanceState)
//
//        webView = WebView(this)
//        setContentView(webView)
//
//        val settings = webView.settings
//        settings.javaScriptEnabled = true
//        settings.domStorageEnabled = true
//        settings.allowFileAccess = true
//        settings.allowContentAccess = true
//
//        webView.webViewClient = WebViewClient()
//        webView.webChromeClient = object : WebChromeClient() {
//            override fun onShowFileChooser(
//                webView: WebView?,
//                callback: ValueCallback<Array<Uri>>?,
//                params: FileChooserParams?
//            ): Boolean {
//                filePathCallback = callback
//
//                // Intent to pick from gallery
//                val galleryIntent = Intent(Intent.ACTION_GET_CONTENT).apply {
//                    type = "image/*"
//                    addCategory(Intent.CATEGORY_OPENABLE)
//                }
//
//                // Launch selector
//                fileChooserLauncher.launch(Intent.createChooser(galleryIntent, "Select Image"))
//                return true
//            }
//        }
//
//        webView.loadUrl("https://bogged-jab-unmatched.ngrok-free.dev")
//    }
//
//    override fun onBackPressed() {
//        if (webView.canGoBack()) {
//            webView.goBack()
//        } else {
//            super.onBackPressed()
//        }
//    }
//}


//package com.example.plantaiapp
//
//import android.app.Activity
//import android.content.Intent
//import android.net.Uri
//import android.os.Bundle
//import android.os.Environment
//import android.provider.MediaStore
//import android.webkit.*
//import androidx.activity.ComponentActivity
//import androidx.activity.result.contract.ActivityResultContracts
//import androidx.core.content.FileProvider
//import java.io.File
//import java.io.IOException
//import java.text.SimpleDateFormat
//import java.util.*
//
//class MainActivity : ComponentActivity() {
//
//    private lateinit var webView: WebView
//    private var filePathCallback: ValueCallback<Array<Uri>>? = null
//    private var currentPhotoPath: String? = null
//
//    private val fileChooserLauncher =
//        registerForActivityResult(ActivityResultContracts.StartActivityForResult()) { result ->
//            val uris: Array<Uri>? = if (result.resultCode == Activity.RESULT_OK) {
//                if (result.data?.data != null) {
//                    arrayOf(result.data!!.data!!)
//                } else if (currentPhotoPath != null) {
//                    arrayOf(Uri.fromFile(File(currentPhotoPath!!)))
//                } else null
//            } else null
//
//            filePathCallback?.onReceiveValue(uris)
//            filePathCallback = null
//        }
//
//    override fun onCreate(savedInstanceState: Bundle?) {
//        super.onCreate(savedInstanceState)
//
//        webView = WebView(this)
//        setContentView(webView)
//
//        val settings = webView.settings
//        settings.javaScriptEnabled = true
//        settings.domStorageEnabled = true
//        settings.allowFileAccess = true
//        settings.allowContentAccess = true
//
//        webView.webViewClient = WebViewClient()
//        webView.webChromeClient = object : WebChromeClient() {
//            override fun onShowFileChooser(
//                webView: WebView?,
//                callback: ValueCallback<Array<Uri>>?,
//                params: FileChooserParams?
//            ): Boolean {
//                filePathCallback = callback
//
//                // 1. Create Camera Intent
//                val takePictureIntent = Intent(MediaStore.ACTION_IMAGE_CAPTURE)
//                if (takePictureIntent.resolveActivity(packageManager) != null) {
//                    val photoFile: File? = try {
//                        createImageFile()
//                    } catch (ex: IOException) {
//                        null
//                    }
//                    if (photoFile != null) {
//                        currentPhotoPath = photoFile.absolutePath
//                        val photoURI = FileProvider.getUriForFile(
//                            this@MainActivity,
//                            "${applicationContext.packageName}.provider",
//                            photoFile
//                        )
//                        takePictureIntent.putExtra(MediaStore.EXTRA_OUTPUT, photoURI)
//                    }
//                }
//
//                // 2. Create Gallery Intent
//                val galleryIntent = Intent(Intent.ACTION_GET_CONTENT).apply {
//                    type = "image/*"
//                    addCategory(Intent.CATEGORY_OPENABLE)
//                }
//
//                // 3. Combine them
//                val chooserIntent = Intent.createChooser(galleryIntent, "Select Image Source")
//                chooserIntent.putExtra(Intent.EXTRA_INITIAL_INTENTS, arrayOf(takePictureIntent))
//
//                fileChooserLauncher.launch(chooserIntent)
//                return true
//            }
//        }
//
//        webView.loadUrl("https://bogged-jab-unmatched.ngrok-free.dev")
//    }
//
//    @Throws(IOException::class)
//    private fun createImageFile(): File {
//        val timeStamp: String = SimpleDateFormat("yyyyMMdd_HHmmss", Locale.getDefault()).format(Date())
//        val storageDir: File? = getExternalFilesDir(Environment.DIRECTORY_PICTURES)
//        return File.createTempFile("JPEG_${timeStamp}_", ".jpg", storageDir)
//    }
//
//    override fun onBackPressed() {
//        if (webView.canGoBack()) {
//            webView.goBack()
//        } else {
//            super.onBackPressed()
//        }
//    }
//}

package com.example.plantaiapp

import android.Manifest
import android.app.Activity
import android.content.Intent
import android.content.pm.PackageManager
import android.net.Uri
import android.os.Bundle
import android.os.Environment
import android.provider.MediaStore
import android.webkit.*
import androidx.activity.ComponentActivity
import androidx.activity.result.contract.ActivityResultContracts
import androidx.core.app.ActivityCompat
import androidx.core.content.ContextCompat
import androidx.core.content.FileProvider
import java.io.File
import java.io.IOException
import java.text.SimpleDateFormat
import java.util.*

class MainActivity : ComponentActivity() {

    private lateinit var webView: WebView
    private var filePathCallback: ValueCallback<Array<Uri>>? = null
    private var currentPhotoPath: String? = null

    // Permission request launcher
    private val requestPermissionLauncher = registerForActivityResult(ActivityResultContracts.RequestPermission()) { isGranted ->
        if (!isGranted) {
            // Permission denied - handle this if needed
        }
    }

    private val fileChooserLauncher = registerForActivityResult(ActivityResultContracts.StartActivityForResult()) { result ->
        val uris: Array<Uri>? = if (result.resultCode == Activity.RESULT_OK) {
            if (result.data?.data != null) {
                arrayOf(result.data!!.data!!)
            } else if (currentPhotoPath != null) {
                arrayOf(Uri.fromFile(File(currentPhotoPath!!)))
            } else null
        } else null
        filePathCallback?.onReceiveValue(uris)
        filePathCallback = null
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        webView = WebView(this)
        setContentView(webView)

        // Request Permissions on Startup
        if (ContextCompat.checkSelfPermission(this, Manifest.permission.CAMERA) != PackageManager.PERMISSION_GRANTED) {
            ActivityCompat.requestPermissions(this, arrayOf(Manifest.permission.CAMERA, Manifest.permission.READ_EXTERNAL_STORAGE), 1)
        }

        val settings = webView.settings
        settings.javaScriptEnabled = true
        settings.domStorageEnabled = true
        settings.allowFileAccess = true
        settings.allowContentAccess = true

        webView.webViewClient = WebViewClient()
        webView.webChromeClient = object : WebChromeClient() {
            override fun onShowFileChooser(webView: WebView?, callback: ValueCallback<Array<Uri>>?, params: FileChooserParams?): Boolean {
                filePathCallback = callback

                val takePictureIntent = Intent(MediaStore.ACTION_IMAGE_CAPTURE)
                var photoFile: File? = null
                try {
                    photoFile = createImageFile()
                    currentPhotoPath = photoFile.absolutePath
                } catch (ex: IOException) { ex.printStackTrace() }

                if (photoFile != null) {
                    val photoURI = FileProvider.getUriForFile(this@MainActivity, "${applicationContext.packageName}.provider", photoFile)
                    takePictureIntent.putExtra(MediaStore.EXTRA_OUTPUT, photoURI)
                }

                val galleryIntent = Intent(Intent.ACTION_GET_CONTENT).apply { type = "image/*"; addCategory(Intent.CATEGORY_OPENABLE) }
                val chooserIntent = Intent.createChooser(galleryIntent, "Select Image Source")
                chooserIntent.putExtra(Intent.EXTRA_INITIAL_INTENTS, arrayOf(takePictureIntent))
                fileChooserLauncher.launch(chooserIntent)
                return true
            }
        }
        webView.loadUrl("https://bogged-jab-unmatched.ngrok-free.dev")
    }

    private fun createImageFile(): File {
        val timeStamp = SimpleDateFormat("yyyyMMdd_HHmmss", Locale.getDefault()).format(Date())
        return File.createTempFile("JPEG_${timeStamp}_", ".jpg", getExternalFilesDir(Environment.DIRECTORY_PICTURES))
    }
}