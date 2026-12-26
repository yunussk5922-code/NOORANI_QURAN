[app]

title = NOORANI QURAN

package.name = nooraniquran

package.domain = org.nooraniquran

source.dir = .

source.include_exts = py,png,jpg,kv,atlas,ttf,json,txt

source.exclude_dirs = venv,.git,__pycache__,.buildozer

version = 1.0.0

requirements = python3,kivy,arabic-reshaper,python-bidi

orientation = portrait

fullscreen = 0

android.api = 33

android.minapi = 23

android.ndk = 25b

android.archs = arm64-v8a

android.permissions = INTERNET

android.accept_sdk_license = True
android.skip_update = True

[buildozer]

log_level = 2

warn_on_root = 1
