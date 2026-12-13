# Sumo for Android
Sumo (web: `web/`, run `python web/build.py`) wrapped as an Android app (Capacitor). `www/index.html` is the single-file Sumo page; the app adds native HTTP
(broker APIs and NSE archive files without the browser's cross-site block) and local notifications.
Push to main: GitHub Actions builds `Sumo-apk`. Signing key: repo secrets SUMO_KEYSTORE_B64 / SUMO_KEYSTORE_PASSWORD
(without them the APK is signed with a throwaway debug key, so later versions won't install over it).
No connection to Morning Lover. No keys or accounts in this repo.
