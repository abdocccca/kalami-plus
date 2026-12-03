#!/usr/bin/env python3
"""Rebrand the Kalami fork (based on Nekogram) at build time.

Only text nodes and known config values are rewritten, so resource names
referenced from Java/manifest stay intact.
"""
import pathlib
import re

ROOT = pathlib.Path(".")
NEW_NAME = "Kalami"
PKG = "app.kalami.messenger"


def rebrand_strings(path):
    p = ROOT / path
    if not p.exists():
        return
    t = p.read_text(encoding="utf-8")
    # Text nodes only: >...Nekogram...<  (attribute values untouched)
    t = re.sub(r">([^<>]*)Nekogram([^<>]*)<",
               lambda m: ">" + m.group(1) + NEW_NAME + m.group(2) + "<", t)
    t = re.sub(r'<string name="AppName">[^<]*</string>',
               '<string name="AppName">%s</string>' % NEW_NAME, t)
    t = re.sub(r'<string name="AppNameBeta">[^<]*</string>',
               '<string name="AppNameBeta">%s Beta</string>' % NEW_NAME, t)
    p.write_text(t, encoding="utf-8")
    print("strings:", path, "kalami hits:", t.count(NEW_NAME))


def rebrand_manifest():
    p = ROOT / "TMessagesProj/src/main/AndroidManifest.xml"
    t = p.read_text(encoding="utf-8")
    t = re.sub(r"@mipmap/ic_launcher", "@drawable/ic_kalami", t)
    t = re.sub(r"@mipmap/icon_[0-9]+_launcher", "@drawable/ic_kalami", t)
    p.write_text(t, encoding="utf-8")
    print("manifest icons rewritten")


ICON = """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
  <path android:fillColor="#4A3F8C" android:pathData="M0,0h108v108L0,108z"/>
  <path android:fillColor="#FFFFFF" android:pathData="M54,26c-16,0 -29,11 -29,25c0,8 4,15 10,20l-3,11l12,-6c3,1 6,1 10,1c16,0 29,-11 29,-26c0,-14 -13,-25 -29,-25z"/>
</vector>
"""


def write_icon():
    p = ROOT / "TMessagesProj/src/main/res/drawable/ic_kalami.xml"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(ICON, encoding="utf-8")
    print("icon written")


def patch_gradle():
    p = ROOT / "gradle.properties"
    t = p.read_text(encoding="utf-8")
    t = re.sub(r"^APP_PACKAGE=.*$", "APP_PACKAGE=" + PKG, t, flags=re.M)
    t = re.sub(r"^APP_VERSION_NAME=.*$", "APP_VERSION_NAME=1.0.0", t, flags=re.M)
    p.write_text(t, encoding="utf-8")

    b = ROOT / "TMessagesProj_App/build.gradle"
    t = b.read_text(encoding="utf-8")
    t = t.replace('include "armeabi-v7a", "arm64-v8a", "x86", "x86_64"',
                  'include "arm64-v8a", "armeabi-v7a"')
    b.write_text(t, encoding="utf-8")
    print("gradle patched:", [l for l in t.splitlines() if "include " in l][:2])


def write_firebase():
    p = ROOT / "TMessagesProj_App/google-services.json"
    if p.exists() and p.stat().st_size > 50:
        t = p.read_text(encoding="utf-8")
        t = t.replace("tw.nekomimi.nekogram", PKG)
        p.write_text(t, encoding="utf-8")
        print("google-services.json package patched")
        return
    p.write_text("""{
  "project_info": {
    "project_number": "123456789012",
    "project_id": "kalami-messenger",
    "storage_bucket": "kalami-messenger.appspot.com"
  },
  "client": [
    {
      "client_info": {
        "mobilesdk_app_id": "1:123456789012:android:0123456789abcdef",
        "android_client_info": { "package_name": "%s" }
      },
      "oauth_client": [],
      "api_key": [ { "current_key": "AIzaSyDUMMYKEYDUMMYKEYDUMMYKEYDUMMYKEY0" } ],
      "services": { "appinvite_service": { "other_platform_oauth_client": [] } }
    }
  ],
  "configuration_version": "1"
}
""" % PKG, encoding="utf-8")
    print("google-services.json written")


if __name__ == "__main__":
    rebrand_strings("TMessagesProj/src/main/res/values/strings.xml")
    rebrand_strings("TMessagesProj/src/main/res/values-ar/strings.xml")
    rebrand_manifest()
    write_icon()
    patch_gradle()
    write_firebase()
    print("rebrand complete")
