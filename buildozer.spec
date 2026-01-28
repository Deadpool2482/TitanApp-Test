[app]
title = My Titan App
package.name = titanapp
package.domain = org.titan
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json

requirements = python3,kivy==2.3.0,kivymd==1.2.0,pillow,urllib3,chardet,idna,requests
orientation = portrait
fullscreen = 1
android.permissions = INTERNET,ACCESS_NETWORK_STATE,INTERNET
android.api = 33
android.minapi = 21
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
p4a.branch = master
