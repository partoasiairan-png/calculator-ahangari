
[app]

title = Calculator Ahangari
package.name = calculatorahangari
package.domain = org.ahangari
source.dir = .
source.include_exts = py,ttf
version = 1.0

requirements = python3,kivy,arabic-reshaper,python-bidi==0.4.2

orientation = portrait
fullscreen = 0

android.api = 35
android.minapi = 24
android.archs = arm64-v8a

android.sdk_path = /usr/local/lib/android/sdk
android.skip_update = True
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1