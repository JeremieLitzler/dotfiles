---
name: android-aab-to-apk
description: Convert an Android App Bundle (.aab) into a single debug-signed APK for sideloading on a test device.
---

# Android AAB to APK

1. Use the `.aab` path supplied by the user or already established in the conversation. If no path is known, ask for it. In WSL, convert Windows paths with `wslpath -u`.
2. Run `bash "<skill base directory>/scripts/build-apk.sh" "<bundle path>"`. Pass an optional second argument if the user requests a particular `.apk` output path. The default is `app.apk` beside the bundle; if that name is taken, use the next available numbered name (`app-2.apk`, `app-3.apk`, and so on). If an explicitly requested output path is taken, report that it already exists.
3. If Java, `unzip`, `bundletool`, or the debug keystore is missing, refer to steps 1 and 2 of [README.md](README.md) for setup. Reuse the same debug keystore for updates to earlier builds signed with it.
4. Report the APK path only after the script succeeds. For a path under `/mnt/c`, include its Windows equivalent using `wslpath -w`. For transfer and installation, point to step 4 of [README.md](README.md).
