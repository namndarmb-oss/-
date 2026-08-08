[app]
title = NotifForwarder
package.name = notifforwarder
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,java
version = 1.0
requirements = python3,kivy,requests,pyjnius
orientation = portrait
android.permissions = INTERNET, FOREGROUND_SERVICE, BIND_NOTIFICATION_LISTENER_SERVICE
android.api = 31
android.minapi = 21
android.ndk = 23b
android.sdk = 31
android.gradle_dependencies = 
android.add_src = src/main/java
android.manifest = AndroidManifest.xml
android.services = service.py:foreground
p4a.branch = develop

[buildozer]
log_level = 2
warn_on_root = 1
