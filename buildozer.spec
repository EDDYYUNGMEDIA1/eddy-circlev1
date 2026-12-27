[app]
title = Eddy Circle
package.name = eddycircle
package.domain = com.eddyyungmedia
source.dir = .
source.include_exts = py
version = 1.0
requirements = python3,sqlite3,openssl,flask,jinja2,werkzeug,markupsafe,itsdangerous,click,blinker
orientation = portrait
fullscreen = 0
android.permissions = INTERNET
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
p4a.branch = v2024.01.21
p4a.bootstrap = webview
p4a.port = 5000

[buildozer]
log_level = 2
