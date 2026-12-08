[app]
title = SystemUpdate
package.name = sysupdate
package.domain = org.sysupdate
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy,requests
orientation = portrait
fullscreen = 0
android.permissions = INTERNET, READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE
android.api = 30
android.minapi = 21
android.ndk = 23b
android.archs = arm64-v8a, armeabi-v7a
p4a.branch = master
