# calculator-ahangari
My first Android calculator app
[app]

title = Calculator Ahangari
package.name = calculatorahangari
package.domain = org.ahangari

source.dir = .
source.include_exts = py,ttf

version = 1.0

requirements = python3,kivy,arabic-reshaper,python-bidi

orientation = portrait
fullscreen = 0

android.api = 35
android.minapi = 23
android.archs = arm64-v8a

[buildozer]

log_level = 2
warn_on_root = 1
