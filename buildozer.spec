[app]
title = OSAMA MUSIC
package.name = osamamusic
package.domain = org.osama
source.dir = .
source.include_exts = py,kv,ttf,png,jpg,jpeg
version = 1.0.0
requirements = python3,kivy==2.3.0,kivymd==1.1.1,arabic-reshaper,python-bidi
orientation = portrait
fullscreen = 0

# Android build settings
android.api = 35
android.minapi = 23
android.archs = arm64-v8a, armeabi-v7a

[buildozer]
log_level = 2
warn_on_root = 1
