#!/usr/bin/env bash
# 随机抽取 · Android 离线构建（纯原生 WebView 壳，无 Gradle / 无第三方依赖）
#
# 出包：改 android/version.env（VERSION_CODE 递增 / VERSION_NAME）→ 打 tag v<VERSION_NAME> 推送，CI 自动出 APK。
# 本地：ANDROID_SDK_ROOT=... ./build.sh
#
# 覆盖安装能继承数据的三要素（任意一项变了，老用户就装不上或读不到旧数据）：
#   1. 包名 io.github.qqq80.randompicker
#   2. 签名密钥 keystore/randompicker.jks
#   3. 页面 origin https://localhost/
# 名单与记录存在 WebView 的 localStorage，位于 /data/data/<包名>/app_webview/，覆盖安装不会被清掉。
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
SDK="${ANDROID_SDK_ROOT:-${ANDROID_HOME:-/opt/android-sdk}}"
OUT="$ROOT/build"

if [[ -f "$ROOT/version.env" ]]; then
  _VC="${VERSION_CODE:-}"; _VN="${VERSION_NAME:-}"
  set -a; . "$ROOT/version.env"; set +a
  [[ -n "$_VC" ]] && VERSION_CODE="$_VC"
  [[ -n "$_VN" ]] && VERSION_NAME="$_VN"
fi

if [[ -z "${BT:-}" ]]; then
  BT="$SDK/build-tools/34.0.0"
  [[ -d "$BT" ]] || BT="$(ls -d "$SDK"/build-tools/34.* 2>/dev/null | sort -V | tail -1 || true)"
fi
AJAR="${ANDROID_JAR:-$SDK/platforms/android-34/android.jar}"

VC="${VERSION_CODE:-1}"
VN="${VERSION_NAME:-1.0.0}"
APK="$ROOT/随机抽取-v${VN}.apk"
KS="$ROOT/keystore/randompicker.jks"
KSP="$ROOT/keystore/keystore.properties"

[[ -f "$AJAR" ]] || { echo "[x] 缺少 android.jar: $AJAR"; exit 1; }
[[ -x "$BT/aapt2" ]] || { echo "[x] 缺少 build-tools 34: $BT"; exit 1; }
[[ -f "$ROOT/app/assets/random-picker.html" ]] || { echo "[x] 缺少 app/assets/random-picker.html"; exit 1; }

mkdir -p "$ROOT/keystore" "$OUT"

if [[ -n "${RP_REQUIRE_EXISTING_KEY:-}" && ! -f "$KS" ]]; then
  echo "[x] 未找到签名密钥 $KS（RP_REQUIRE_EXISTING_KEY 已开启，拒绝新生成密钥）"
  exit 1
fi

if [[ ! -f "$KS" ]]; then
  KS_PASS="${RP_KS_PASS:-$(python3 -c 'import secrets;print(secrets.token_hex(16))')}"
  keytool -genkeypair -v -keystore "$KS" -alias randompicker \
    -keyalg RSA -keysize 2048 -validity 10950 \
    -storepass "$KS_PASS" -keypass "$KS_PASS" \
    -dname "CN=Random Picker, OU=Personal, O=qqq80, L=CN, ST=CN, C=CN" >/dev/null 2>&1
  umask 077
  printf 'storePassword=%s\nkeyPassword=%s\nkeyAlias=randompicker\n' "$KS_PASS" "$KS_PASS" > "$KSP"
  chmod 600 "$KSP"
  echo "[+] 已生成签名密钥（密码随机，仅存 keystore/keystore.properties）"
fi
KS_PASS="${RP_KS_PASS:-$(sed -n 's/^storePassword=//p' "$KSP" | head -1)}"
[[ -n "$KS_PASS" ]] || { echo "[x] 读不到签名密码"; exit 1; }

echo "[1/8] 编译资源"
rm -rf "$OUT"; mkdir -p "$OUT/flat" "$OUT/gen" "$OUT/classes" "$OUT/dex"
"$BT/aapt2" compile --dir "$ROOT/app/res" -o "$OUT/flat/"

echo "[2/8] 生成 Manifest (versionCode=$VC, versionName=$VN)"
MAN="$OUT/AndroidManifest.xml"
sed -e "s/__VERSION_CODE__/$VC/g" -e "s/__VERSION_NAME__/$VN/g" \
  "$ROOT/app/AndroidManifest.xml" > "$MAN"

echo "[3/8] 链接资源 + 生成 R.java"
FLATS=$(find "$OUT/flat" -name '*.flat' | sort)
"$BT/aapt2" link -o "$OUT/base.apk" \
  -I "$AJAR" --manifest "$MAN" \
  --java "$OUT/gen" --auto-add-overlay \
  -A "$ROOT/app/assets" \
  $FLATS

echo "[4/8] 编译 Java"
SRCS=$(find "$ROOT/app/java" "$OUT/gen" -name '*.java' | sort)
javac --release 8 -encoding UTF-8 -classpath "$AJAR" -d "$OUT/classes" $SRCS

echo "[5/8] 转 dex"
CLASSES=$(find "$OUT/classes" -name '*.class' | sort)
"$BT/d8" --lib "$AJAR" --min-api 26 --output "$OUT/dex" $CLASSES

echo "[6/8] 打包 classes.dex"
cp "$OUT/base.apk" "$OUT/unsigned.apk"
(cd "$OUT/dex" && zip -q -X "$OUT/unsigned.apk" classes.dex)

echo "[7/8] 对齐"
"$BT/zipalign" -f 4 "$OUT/unsigned.apk" "$OUT/aligned.apk"

echo "[8/8] 签名 + 校验"
"$BT/apksigner" sign \
  --ks "$KS" --ks-key-alias randompicker \
  --ks-pass "pass:$KS_PASS" --key-pass "pass:$KS_PASS" \
  --v1-signing-enabled true --v2-signing-enabled true --v3-signing-enabled true \
  --out "$APK" "$OUT/aligned.apk"
"$BT/apksigner" verify --verbose "$APK" | head -8

echo
echo "=== APK 信息 ==="
"$BT/aapt" dump badging "$APK" | head -8
ls -lh "$APK"
echo "[OK] 输出: $APK"
