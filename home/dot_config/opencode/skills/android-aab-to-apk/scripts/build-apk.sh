#!/usr/bin/env bash
set -euo pipefail

fail() {
  printf '%s\n' "$*" >&2
  exit 1
}

if (( $# < 1 || $# > 2 )); then
  fail "Usage: bash $0 INPUT.aab [OUTPUT.apk]"
fi

bundle_path=$1
[[ "$bundle_path" == *.aab && -f "$bundle_path" && -r "$bundle_path" ]] \
  || fail "Expected a readable .aab file: $bundle_path"

output_path=${2-"$(dirname -- "$bundle_path")/app.apk"}
[[ "$output_path" == *.apk ]] || fail "Output path must end in .apk: $output_path"
output_dir=$(CDPATH= cd -- "$(dirname -- "$output_path")" && pwd -P) \
  || fail "Output directory does not exist: $(dirname -- "$output_path")"
output_path="$output_dir/$(basename -- "$output_path")"
[[ ! -e "$output_path" && ! -L "$output_path" ]] \
  || fail "Output already exists. Choose a different .apk path: $output_path"

for tool in java unzip; do
  command -v "$tool" >/dev/null || fail "Missing $tool. See step 1 in the skill README."
done

bundletool="$HOME/bundletool.jar"
keystore="$HOME/.android/debug.keystore"
[[ -f "$bundletool" && -r "$bundletool" ]] \
  || fail "Missing bundletool: $bundletool. See step 1 in the skill README."
[[ -f "$keystore" && -r "$keystore" ]] \
  || fail "Missing debug keystore: $keystore. See step 2 in the skill README."

work_dir=$(mktemp -d -- "$output_dir/.aab-to-apk.XXXXXXXX")
trap 'rm -f -- "$work_dir/bundle.apks" "$work_dir/universal.apk"; rmdir -- "$work_dir"' EXIT

java -jar "$bundletool" build-apks \
  --bundle="$bundle_path" \
  --output="$work_dir/bundle.apks" \
  --mode=universal \
  --ks="$keystore" \
  --ks-key-alias=androiddebugkey \
  --ks-pass=pass:android \
  --key-pass=pass:android >&2

unzip -q "$work_dir/bundle.apks" universal.apk -d "$work_dir"
[[ -s "$work_dir/universal.apk" ]] || fail "bundletool did not produce a usable universal APK."

mv -nT -- "$work_dir/universal.apk" "$output_path"
[[ ! -e "$work_dir/universal.apk" ]] \
  || fail "Output already exists. Choose a different .apk path: $output_path"
printf '%s\n' "$output_path"
