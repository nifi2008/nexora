[app]
title = NEXORA Calculator
package.name = nexoracalculator
package.domain = com.nexora
source.dir = .
source.include_exts = py,kv,png,jpg,atlas,ttf
version = 1.0.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0
android.api = 35
android.minapi = 24
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = False
android.ndk_api = 24
android.ndk = 28c
android.accept_sdk_license = true

[buildozer]
log_level = 2
warn_on_root = 1
