# Convert an Android App Bundle to a test APK

This workflow uses Ubuntu in WSL to build one APK you can install on a personal Android phone. USB file transfer works without Android Studio, ADB, or USB debugging.

## 1. Install the tools in WSL

Run these commands once:

```bash
sudo apt update
sudo apt install openjdk-21-jdk-headless unzip

curl -fL https://github.com/google/bundletool/releases/download/1.18.3/bundletool-all-1.18.3.jar \
  -o "$HOME/bundletool.jar"
```

## 2. Create a debug signing key

If `~/.android/debug.keystore` already exists, reuse it. Otherwise, create it once:

```bash
mkdir -p "$HOME/.android"
keytool -genkeypair \
  -keystore "$HOME/.android/debug.keystore" \
  -storepass android -keypass android \
  -alias androiddebugkey -keyalg RSA -keysize 2048 \
  -validity 10000 -dname "CN=Android Debug"
```

## 3. Build the APK

In OpenCode, use `@android-aab-to-apk` and give it the path to the `.aab` file. You can also run the script directly in WSL:

```bash
bash "$HOME/.config/opencode/skills/android-aab-to-apk/scripts/build-apk.sh" \
  /mnt/c/Users/<your-user>/Downloads/app-beta-release.aab
```

The example creates `C:\Users\<your-user>\Downloads\app.apk`. If `app.apk` already exists, pass a new `.apk` output path as the second argument.

## 4. Send and install the APK on your phone

- **USB:** Connect and unlock the phone, select **File transfer**, and use Windows File Explorer to copy `app.apk` to the phone’s **Downloads** folder.
- **Email to yourself:** Outlook and Gmail can block direct `.apk` attachments. Try renaming a copy of `app.apk` to `app.zip` and attaching it. If Explorer hides the extension, turn on **View > Show > File name extensions** first. On the phone, save `app.zip` and rename it back to `app.apk` in the Files app. This is a rename only; there is nothing to extract. If the renamed attachment is still blocked, email yourself a link to the original `app.apk` via Google Drive or OneDrive. See [Microsoft’s attachment guidance](https://support.microsoft.com/en-us/outlook/blocked-attachments-in-outlook) and [Gmail’s attachment rules](https://support.google.com/mail/answer/6590).

Open `app.apk` from the phone’s Files app and tap **Install**. If prompted, allow **Install unknown apps** for the app opening the APK.

If the same app is already installed with a different signing key, Android won’t install this test APK over it. To keep existing app data, use an update with the same signing key, such as a Play test-track release for a Play-installed app. Uninstalling the existing copy allows a fresh install but can remove its local data.
