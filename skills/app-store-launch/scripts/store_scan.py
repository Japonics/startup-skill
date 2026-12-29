#!/usr/bin/env python3
"""Reads a mobile app project offline and lists what can stop it at the App Store or Google Play.

Reads: Info.plist, project.pbxproj, PrivacyInfo.xcprivacy, *.entitlements, AndroidManifest.xml, network
security configuration, build.gradle(.kts), libs.versions.toml, pubspec.yaml, package.json, app.json,
app.config.*, capacitor.config.*, Podfile, Podfile.lock, Package.swift, Package.resolved and, for a few
signals only, source files.

Levels:
  blocker   a store is likely to refuse this, or the app breaks. Fix before submitting
  fix       wrong or risky, or needs a declaration
  question  the files cannot answer it. A person must
  note      worth knowing
Certainty: "seen" is in a file. "likely" is worked out from what is there or missing: confirm it.

It makes no network request, runs nothing from the project and changes nothing. It does not print
source lines, keys or values, except purpose texts, identifiers, version numbers and host names.
It does not know the stores' current minimum levels: read them on the official page and pass them.

    store_scan.py ./my-app
    store_scan.py ./my-app --android-target 99 --format json --out scan.json
    store_scan.py ./my-app --fail-on blocker

Exit code: 0 done, 1 findings at or above --fail-on, 2 wrong use.
Python 3.9 or newer, standard library only. Rules and SDK names: scan_rules.json next to this file.
"""
import argparse
import datetime
import json
import os
import plistlib
import re
import sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
SKIP = {"node_modules", ".git", "Pods", "build", "dist", "DerivedData", ".gradle", ".dart_tool", ".expo", ".idea", ".symlinks", "Carthage",
        "vendor", "venv", ".venv", "__pycache__", ".next", "coverage", "xcuserdata", ".build", "ephemeral"}
CODE = {".swift", ".m", ".mm", ".kt", ".java", ".dart", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte", ".html"}
NATIVE_IOS = {".swift", ".m", ".mm"}
MAX_BYTES, MAX_FILES, MAX_CODE_FILES = 3_000_000, 60_000, 6_000
LEVELS = ["blocker", "fix", "question", "note"]
ANDROID = "{http://schemas.android.com/apk/res/android}"
TOOLS = "{http://schemas.android.com/tools}"
GUIDE = "https://developer.apple.com/app-store/review/guidelines/"
PLAY = "https://support.google.com/googleplay/android-developer/answer/"
TEST_PATH = re.compile(r"(^|/)(tests?|__tests__|androidTest|[A-Za-z]*UITests|[A-Za-z]*Tests|e2e|spec|storybook|\.storybook|mocks?|__mocks__)(/|$)|\.(test|spec|stories)\.", re.I)

SIGNALS = {
    "account": re.compile(r"createUserWithEmail|signUp\b|sign_up\b|signUpWith|\bregisterUser|create[_-]?account|/auth/register|/signup\b", re.I),
    "deletion": re.compile(r"delete[_-]?(my[_-]?)?account|delete[_-]?user\b|account[_/-]?delet|remove[_-]?account|close[_-]?account|/account/delete|"
                           r"usu[nń][_ -]?konto|usuni[eę]ci\w* konta|konto[_ -]?l[oö]schen|supprimer (mon |le |votre )?compte|account verwijderen|konto kustuta", re.I),
    "apple_signin": re.compile(r"ASAuthorizationAppleID|SignInWithApple|signInWithApple|appleAuth\b|AppleAuthentication|provider:\s*['\"]apple['\"]|OAuthProvider\.apple", re.I),
    "social_signin": re.compile(r"GIDSignIn|signInWithGoogle|GoogleAuthProvider|FacebookAuthProvider|provider:\s*['\"](google|facebook|linkedin(_oidc)?|twitter|github)['\"]|OAuthProvider\.(google|facebook|twitter)"),
    "restore": re.compile(r"restorePurchases|restoreCompletedTransactions|AppStore\.sync|getAvailablePurchases|restore[_-]?purchases", re.I),
    "ai_host": re.compile(r"api\.openai\.com|api\.anthropic\.com|generativelanguage\.googleapis\.com|api\.mistral\.ai|api\.deepseek\.com|api\.groq\.com|openrouter\.ai|api\.perplexity\.ai|api\.x\.ai"),
    "ugc": re.compile(r"create[_-]?(post|comment|review)\b|add[_-]?comment|post[_-]?comment|sendMessage\b|ChatScreen|/comments?\b", re.I),
    "report": re.compile(r"report[_-]?(user|content|post|comment|abuse|message)|flag[_-]?(content|post)|zg[lł]o[sś]", re.I),
    "block": re.compile(r"block[_-]?user|blocked[_-]?users|zablokuj", re.I),
    "review_prompt": re.compile(r"SKStoreReviewController|requestReview|AppStore\.requestReview|in_app_review|expo-store-review|ReviewManagerFactory"),
    "placeholder": re.compile(r"lorem ipsum|coming soon|wkr[oó]tce dost[eę]pne", re.I),
    "local_host": re.compile(r"https?://(localhost|127\.0\.0\.1|10\.0\.2\.2|192\.168\.\d+\.\d+)(:\d+)?"),
    "plain_http": re.compile(r"\bhttp://(?!localhost|127\.0\.0\.1|10\.0\.2\.2|192\.168\.|schemas\.|www\.w3\.org|ns\.adobe|www\.apple\.com/DTDs|xmlns\.|purl\.org|example\.)([a-z0-9.-]+\.[a-z]{2,})", re.I),
}
REQUIRED_KEY_BY_CODE = {
    "NSCameraUsageDescription": r"\bAVCaptureDevice\b|\.sourceType\s*=\s*\.camera|UIImagePickerControllerSourceTypeCamera",
    "NSMicrophoneUsageDescription": r"\bAVAudioRecorder\b|requestRecordPermission",
    "NSContactsUsageDescription": r"\bCNContactStore\b",
    "NSLocationWhenInUseUsageDescription": r"requestWhenInUseAuthorization|requestAlwaysAuthorization",
    "NSPhotoLibraryUsageDescription": r"PHPhotoLibrary\.requestAuthorization",
    "NSUserTrackingUsageDescription": r"ATTrackingManager",
    "NSHealthShareUsageDescription": r"\bHKHealthStore\b",
    "NSSpeechRecognitionUsageDescription": r"\bSFSpeechRecognizer\b",
}
VAGUE = re.compile(r"better experience|improve (the|your) experience|\bTODO\b|lorem|^(we|this app|app|\$\(PRODUCT_NAME\)|the app)\s+(needs?|requires?|uses?|wants?|would like)\s+(access to\s+)?(your |the )?\w+( \w+)?( access| permission)?\.?$|"
                   r"^\W*(camera|location|photos?|microphone|contacts|tracking)( access| permission| usage)?\W*$|^allow \$\(PRODUCT_NAME\) to (access|use) your [\w ]+\.?$", re.I)


class Unreadable(Exception):
    pass


def decode(raw):
    for mark, name in ((b"\xef\xbb\xbf", "utf-8-sig"), (b"\xff\xfe", "utf-16"), (b"\xfe\xff", "utf-16")):
        if raw.startswith(mark):
            return raw.decode(name, "replace")
    if b"\x00" in raw[:200]:
        raise Unreadable("unexpected encoding")
    return raw.decode("utf-8", "replace")


def clean_xml(raw):
    """Text of an XML file with the encoding line removed. Files that define entities are refused: they can grow without limit or
    point at other files."""
    text = decode(raw)
    if re.search(r"<!ENTITY|<!DOCTYPE[^>\[]*\[", text, re.I):
        raise Unreadable("the file defines XML entities. Refused for safety")
    text = re.sub(r"^\s*<\?xml[^>]*\?>", "", text, count=1)
    return re.sub(r"<!DOCTYPE[^>]*>", "", text, count=1, flags=re.I).strip()


def parse_xml(raw):
    try:
        return ET.fromstring(clean_xml(raw))
    except (ET.ParseError, ValueError, RecursionError) as error:
        raise Unreadable(f"not valid XML: {error}")


def parse_plist(raw):
    try:
        data = plistlib.loads(raw if raw.startswith(b"bplist00") else clean_xml(raw).encode("utf-8"))
    except Unreadable:
        raise
    except Exception as error:  # plistlib raises many kinds for broken files
        raise Unreadable(f"not a valid property list: {error}")
    if not isinstance(data, dict):
        raise Unreadable("not a dictionary")
    return data


def short(text, length=110):
    text = re.sub(r"[\x00-\x1f\x7f]+", " ", str(text)).strip()
    return text if len(text) <= length else text[:length - 3] + "..."


class Scan:
    def __init__(self, root, rules, options):
        self.root, self.rules, self.options = root, rules, options
        self.files, self.code, self.findings, self.unread, self.packages = [], [], [], [], {}
        self.usage, self.modes, self.entitlements, self.permissions = {}, {}, {}, {}
        self.plists, self.privacy, self.manifests, self.facts, self.hits = [], [], [], {}, {}
        self.package_scripts, self.reasons_in_code, self.keys_from_code, self.truncated = [], {}, {}, False
        self.expo, self.expo_dynamic, self.capacitor = None, False, None

    # ---- reading ----
    def rel(self, path):
        return os.path.relpath(path, self.root).replace(os.sep, "/")

    def read(self, path):
        try:
            if os.path.getsize(path) > MAX_BYTES:
                raise Unreadable("larger than 3 MB")
            with open(path, "rb") as handle:
                return handle.read()
        except OSError as error:
            raise Unreadable(error.strerror or "cannot be read")

    def walk(self):
        for folder, names, files in os.walk(self.root, followlinks=False):
            names[:] = sorted(n for n in names if n not in SKIP and not os.path.islink(os.path.join(folder, n)))
            for name in sorted(files):
                path = os.path.join(folder, name)
                if os.path.islink(path) or not os.path.isfile(path):
                    continue
                if len(self.files) >= MAX_FILES:
                    self.truncated = True
                    return
                self.files.append(path)

    def add(self, level, area, platform, title, why, do, source, evidence=(), certainty="seen"):
        self.findings.append({"level": level, "area": area, "platform": platform, "title": title, "why": why, "do": do,
                              "certainty": certainty, "source": source, "evidence": sorted(set(evidence))[:8]})

    def dependency(self, name, path):
        name = name.strip().strip("'\"")
        if name:
            self.packages.setdefault(name, set()).add(self.rel(path))

    def load(self):
        handlers = {"Info.plist": self.info_plist, "PrivacyInfo.xcprivacy": self.privacy_manifest, "AndroidManifest.xml": self.manifest,
                    "project.pbxproj": self.pbxproj, "package.json": self.package_json, "app.json": self.app_json, "pubspec.yaml": self.pubspec,
                    "Podfile.lock": self.podfile_lock, "Podfile": self.podfile, "Package.swift": self.swift_package, "Package.resolved": self.resolved,
                    "libs.versions.toml": self.catalog, "build.gradle": self.gradle, "build.gradle.kts": self.gradle,
                    "capacitor.config.json": self.capacitor_config, "capacitor.config.ts": self.capacitor_config, "capacitor.config.js": self.capacitor_config,
                    "app.config.js": self.app_config, "app.config.ts": self.app_config}
        for path in self.files:
            name, rel = os.path.basename(path), self.rel(path)
            handler = handlers.get(name)
            if not handler and name.endswith("-Info.plist") and "GoogleService" not in name:
                handler = self.info_plist
            if not handler and name.endswith(".entitlements"):
                handler = self.entitlement
            if not handler and name.endswith(".xml") and "/res/xml" in rel:
                handler = self.network_config
            if handler and not TEST_PATH.search(rel):
                try:
                    handler(path, self.read(path))
                except Unreadable as error:
                    self.unread.append(f"{rel}: {error}")
                    self.missed(name)
                except (ValueError, TypeError, AttributeError, KeyError, RecursionError) as error:
                    self.unread.append(f"{rel}: unexpected content ({type(error).__name__})")
                    self.missed(name)
            if os.path.splitext(name)[1] in CODE and not TEST_PATH.search(rel) and not re.search(r"\.config\.|\.min\.js$|\.d\.ts$", name):
                self.code.append(path)
        self.scan_code()

    def missed(self, name):
        if name.endswith((".plist", ".xcprivacy", ".entitlements", ".pbxproj")):
            self.facts["ios_seen"] = True
        elif name == "AndroidManifest.xml" or name.startswith("build.gradle"):
            self.facts["android_seen"] = True

    def info_plist(self, path, raw):
        data, rel = parse_plist(raw), self.rel(path)
        extension = "NSExtension" in data
        self.plists.append((rel, data, extension))
        pattern = re.compile(self.rules["ios_usage_key_pattern"])
        for key, value in data.items():
            if pattern.match(key):
                self.usage.setdefault(key, []).append((rel, value))
        modes = data.get("UIBackgroundModes", [])
        for mode in modes if isinstance(modes, list) else []:
            self.modes.setdefault(str(mode), []).append(rel)

    def pbxproj(self, path, raw):
        text, rel = decode(raw), self.rel(path)
        self.facts["xcode_project"] = rel
        for key, value in re.findall(r"INFOPLIST_KEY_(\w+)\s*=\s*(\"(?:[^\"\\]|\\.)*\"|[^;]+);", text):
            value = value.strip().strip('"')
            if re.match(self.rules["ios_usage_key_pattern"], key):
                self.usage.setdefault(key, []).append((rel, value))
            elif key == "ITSAppUsesNonExemptEncryption":
                self.facts["encryption"] = value
        self.facts["ios_deployment_target"] = sorted(set(re.findall(r"IPHONEOS_DEPLOYMENT_TARGET\s*=\s*([\d.]+)", text)))
        self.facts["bundle_ids"] = sorted(set(v.strip('"') for v in re.findall(r"PRODUCT_BUNDLE_IDENTIFIER\s*=\s*([^;]+);", text)))[:6]
        self.facts["manifest_in_project"] = "PrivacyInfo.xcprivacy" in text
        for url in re.findall(r"repositoryURL\s*=\s*\"([^\"]+)\"", text):
            self.dependency(re.sub(r"\.git$", "", url.rstrip("/")).rsplit("/", 1)[-1], path)
        for product in re.findall(r"productName\s*=\s*\"?([\w-]+)\"?;", text):
            self.dependency(product, path)

    def privacy_manifest(self, path, raw):
        data, rel = parse_plist(raw), self.rel(path)
        self.privacy.append((rel, data))

    def entitlement(self, path, raw):
        for key, value in parse_plist(raw).items():
            self.entitlements.setdefault(key, []).append((self.rel(path), value))

    def manifest(self, path, raw):
        root, rel = parse_xml(raw), self.rel(path)
        debug = bool(re.search(r"/(debug|profile)/", rel))
        self.manifests.append((rel, root, debug))
        for tag in ("uses-permission", "uses-permission-sdk-23"):
            for node in root.iter(tag):
                name = node.get(ANDROID + "name", "")
                if name and node.get(TOOLS + "node") == "remove":
                    self.facts.setdefault("removed_permissions", set()).add(name)
                elif name and not debug:
                    self.permissions.setdefault(name, []).append(rel)
        for node in root.iter("service"):
            name = node.get(ANDROID + "permission", "")
            if name.endswith(("BIND_ACCESSIBILITY_SERVICE", "BIND_VPN_SERVICE")):
                self.permissions.setdefault(name, []).append(rel)

    def network_config(self, path, raw):
        if b"cleartextTrafficPermitted" not in raw:
            return
        root, rel = parse_xml(raw), self.rel(path)
        if re.search(r"/(debug|profile)/", rel):
            return
        for node in root.iter():
            if node.tag != "debug-overrides" and str(node.get("cleartextTrafficPermitted", "")).lower() == "true":
                domains = [short(d.text or "", 60) for d in node.iter("domain")]
                self.facts.setdefault("cleartext", []).append(f"{rel} ({'all addresses' if node.tag == 'base-config' else ', '.join(domains) or node.tag})")

    def package_json(self, path, raw):
        data = json.loads(decode(raw))
        for part in ("dependencies", "optionalDependencies"):
            for name in data.get(part) or {}:
                self.dependency(name, path)

    def app_json(self, path, raw):
        data = json.loads(decode(raw))
        if isinstance(data.get("expo"), dict):
            self.expo = (self.rel(path), data["expo"])
            self.read_expo(path)

    def read_expo(self, path):
        rel, expo = self.expo
        ios, android = expo.get("ios") or {}, expo.get("android") or {}
        info = ios.get("infoPlist") or {}
        for key, value in info.items():
            if re.match(self.rules["ios_usage_key_pattern"], key):
                self.usage.setdefault(key, []).append((rel, value))
        for mode in info.get("UIBackgroundModes") or []:
            self.modes.setdefault(str(mode), []).append(rel)
        for key, value in (ios.get("entitlements") or {}).items():
            self.entitlements.setdefault(key, []).append((rel, value))
        if ios.get("usesAppleSignIn"):
            self.entitlements.setdefault("com.apple.developer.applesignin", []).append((rel, True))
        self.plists.append((rel, {**info, **({"ITSAppUsesNonExemptEncryption": ios["config"]["usesNonExemptEncryption"]}
                                             if "usesNonExemptEncryption" in (ios.get("config") or {}) else {})}, False))
        if isinstance(ios.get("privacyManifests"), dict):
            self.privacy.append((rel, ios["privacyManifests"]))
        for name in android.get("permissions") or []:
            full = name if "." in name else "android.permission." + name
            self.permissions.setdefault(full, []).append(rel)
        for name in android.get("blockedPermissions") or []:
            self.facts.setdefault("removed_permissions", set()).add(name if "." in name else "android.permission." + name)
        option_keys = {"cameraPermission": "NSCameraUsageDescription", "microphonePermission": "NSMicrophoneUsageDescription", "photosPermission": "NSPhotoLibraryUsageDescription",
                       "savePhotosPermission": "NSPhotoLibraryAddUsageDescription", "locationWhenInUsePermission": "NSLocationWhenInUseUsageDescription",
                       "locationAlwaysAndWhenInUsePermission": "NSLocationAlwaysAndWhenInUseUsageDescription", "contactsPermission": "NSContactsUsageDescription",
                       "calendarPermission": "NSCalendarsFullAccessUsageDescription", "faceIDPermission": "NSFaceIDUsageDescription", "motionPermission": "NSMotionUsageDescription",
                       "userTrackingPermission": "NSUserTrackingUsageDescription", "speechRecognitionPermission": "NSSpeechRecognitionUsageDescription",
                       "bluetoothAlwaysPermission": "NSBluetoothAlwaysUsageDescription"}
        for plugin in expo.get("plugins") or []:
            if isinstance(plugin, list) and plugin and isinstance(plugin[0], str):
                self.dependency(plugin[0], path)
                for key, value in (plugin[1] if len(plugin) > 1 and isinstance(plugin[1], dict) else {}).items():
                    if key in option_keys and value is not False:
                        self.usage.setdefault(option_keys[key], []).append((rel, value))
            elif isinstance(plugin, str) and not plugin.startswith("."):
                self.dependency(plugin, path)

    def app_config(self, path, raw):
        text, rel = decode(raw), self.rel(path)
        if re.search(r"\b(expo|ios|android|bundleIdentifier)\b", text):
            self.expo_dynamic = True
            for key, value in re.findall(r"['\"]?(NS\w+UsageDescription)['\"]?\s*:\s*['\"`]([^'\"`]*)['\"`]", text):
                self.usage.setdefault(key, []).append((rel, value))
            if "privacyManifests" in text:
                self.privacy.append((rel, None))
            if re.search(r"usesAppleSignIn\s*:\s*true", text):
                self.entitlements.setdefault("com.apple.developer.applesignin", []).append((rel, True))

    def pubspec(self, path, raw):
        section = None
        for line in decode(raw).splitlines():
            top = re.match(r"^(\w[\w-]*):", line)
            if top:
                section = top.group(1)
                continue
            item = re.match(r"^  ([a-z_][a-z0-9_]*):", line)
            if item and section == "dependencies":
                self.dependency(item.group(1), path)

    def podfile_lock(self, path, raw):
        for line in decode(raw).splitlines():
            if re.match(r"^[A-Z ]+:$", line) and line != "PODS:":
                break
            item = re.match(r"^ {2}- \"?([^\s(\":]+)", line)
            if item:
                self.dependency(item.group(1), path)

    def podfile(self, path, raw):
        for name in re.findall(r"^\s*pod\s+['\"]([^'\"]+)['\"]", decode(raw), re.M):
            self.dependency(name, path)

    def swift_package(self, path, raw):
        for url in re.findall(r"\.package\([^)]*url:\s*\"([^\"]+)\"", decode(raw)):
            self.dependency(re.sub(r"\.git$", "", url.rstrip("/")).rsplit("/", 1)[-1], path)

    def resolved(self, path, raw):
        data = json.loads(decode(raw))
        for pin in data.get("pins") or (data.get("object") or {}).get("pins") or []:
            url = pin.get("location") or pin.get("repositoryURL") or pin.get("identity") or ""
            self.dependency(re.sub(r"\.git$", "", url.rstrip("/")).rsplit("/", 1)[-1], path)

    def catalog(self, path, raw):
        text = decode(raw)
        for name in re.findall(r"module\s*=\s*\"([^\"]+)\"", text):
            self.dependency(name, path)
        for group, name in re.findall(r"group\s*=\s*\"([^\"]+)\"\s*,\s*name\s*=\s*\"([^\"]+)\"", text):
            self.dependency(f"{group}:{name}", path)

    def gradle(self, path, raw):
        text, rel = re.sub(r"(?<![:'\"\w])//[^\n]*|/\*[\s\S]*?\*/", "", decode(raw)), self.rel(path)
        for name in re.findall(r"['\"]([\w.-]+:[\w.-]+)(?::[^'\"]*)?['\"]", text):
            self.dependency(name, path)
        for key in ("targetSdk", "minSdk", "compileSdk"):
            for value in re.findall(rf"\b{key}(?:Version)?\s*(?:=|\()?\s*(\d+)", text):
                self.facts.setdefault(key, []).append((int(value), rel))
        block = r"(?:\brelease|getByName\(\s*\"release\"\s*\)|named\(\s*\"release\"\s*\))\s*\{((?:[^{}]|\{[^{}]*\})*)\}"
        for release in re.finditer(block, text):
            body = release.group(1)
            if re.search(r"(?:isDebuggable|debuggable)\s*=?\s*true", body):
                self.facts.setdefault("debuggable", []).append(rel)
            if re.search(r"signingConfig\s*=?\s*signingConfigs\.(?:debug|getByName\(\s*\"debug\"\s*\))", body):
                self.facts.setdefault("debug_signing", []).append(rel)

    def capacitor_config(self, path, raw):
        text = decode(raw)
        url = re.search(r"['\"]?\burl['\"]?\s*:\s*['\"](https?://[^'\"]+)", text)
        self.capacitor = {"file": self.rel(path), "url": url.group(1) if url else None, "cleartext": bool(re.search(r"['\"]?cleartext['\"]?\s*:\s*true", text)),
                          "debugging": bool(re.search(r"['\"]?webContentsDebuggingEnabled['\"]?\s*:\s*true", text))}

    def scan_code(self):
        if len(self.code) > MAX_CODE_FILES:
            self.truncated = True
        for path in self.code[:MAX_CODE_FILES]:
            try:
                text = decode(self.read(path))
            except Unreadable:
                continue
            rel = self.rel(path)
            for key, pattern in SIGNALS.items():
                match = pattern.search(text) or (pattern.search(rel) if key in ("deletion", "report", "block") else None)
                if match:
                    line = text.count("\n", 0, match.start()) + 1 if match.string is text else 1
                    self.hits.setdefault(key, []).append(f"{rel}:{line}" + (f" ({match.group(1)})" if key == "plain_http" else ""))
            if os.path.splitext(path)[1] in NATIVE_IOS:
                for name, pattern in self.rules["required_reason_code"].items():
                    match = re.search(pattern, text)
                    if match:
                        self.reasons_in_code.setdefault(name, []).append(f"{rel}:{text.count(chr(10), 0, match.start()) + 1}")
                for name, pattern in REQUIRED_KEY_BY_CODE.items():
                    match = re.search(pattern, text)
                    if match:
                        self.keys_from_code.setdefault(name, []).append(f"{rel}:{text.count(chr(10), 0, match.start()) + 1}")

    # ---- judging ----
    def sdks(self):
        found = []
        for sdk in self.rules["sdks"]:
            names = [n for n in self.packages for p in sdk["packages"] if n == p or (p.endswith("*") and n.startswith(p[:-1]))]
            if names:
                found.append({**{k: v for k, v in sdk.items() if k != "packages"}, "matched": sorted(set(names)),
                              "files": sorted({f for n in names for f in self.packages[n]})})
        return found

    def platforms(self):
        ios = bool(self.plists or self.facts.get("xcode_project") or self.privacy or self.facts.get("ios_seen"))
        android = bool(self.manifests or self.facts.get("targetSdk") or self.facts.get("android_seen"))
        if self.expo or self.expo_dynamic:
            chosen = (self.expo[1].get("platforms") if self.expo else None) or ["ios", "android"]
            ios, android = ios or "ios" in chosen, android or "android" in chosen
        return ios, android

    def judge(self):
        self.found = self.sdks()
        self.ios, self.android = self.platforms()
        self.kinds = {s["category"]: s for s in self.found}
        self.names = {s["name"] for s in self.found}
        if self.ios:
            self.judge_ios()
        if self.android:
            self.judge_android()
        self.judge_both()
        order = {level: i for i, level in enumerate(LEVELS)}
        self.findings.sort(key=lambda f: (order[f["level"]], f["area"], f["title"]))

    def judge_ios(self):
        source = self.rules["ios_usage_source"]
        purpose = "https://developer.apple.com/help/app-review/guideline-reference/5-1-1-purpose-strings"
        for key, places in sorted(self.usage.items()):
            for rel, value in places:
                if isinstance(value, dict):
                    if not value or any(not str(v).strip() for v in value.values()):
                        self.add("blocker", "purpose texts", "ios", f"{key} is empty", "Apple wants a clear text for each protected resource.", "Write one sentence: feature, use, example.", purpose, [rel])
                elif not isinstance(value, str) or not value.strip():
                    self.add("blocker", "purpose texts", "ios", f"{key} is empty", "The app is stopped by the system or refused when the text is missing.", "Write one sentence: feature, use, example. Or remove the key and the code that asks.", purpose, [rel])
                elif re.fullmatch(r"\$\([\w:]+\)", value.strip()):
                    self.add("question", "purpose texts", "ios", f"{key} comes from a build setting", "The text itself is not in this file.", "Check the final text in the built app.", purpose, [rel])
                elif VAGUE.search(value.strip()) or len(value.strip()) < 25:
                    self.add("fix", "purpose texts", "ios", f"{key} says too little: \"{short(value)}\"", "Apple refuses texts that only name the resource or promise a better experience (5.1.1(ii)).", "Say which feature uses it and give an example. Translate it for each language of the app.", purpose, [rel], "likely")
        need = {}
        for sdk in self.found:
            for key in sdk.get("ios_keys", []):
                need.setdefault(key, []).extend(sdk["files"])
        for key, where in self.keys_from_code.items():
            need.setdefault(key, []).extend(where)
        for key, where in sorted(need.items()):
            family = "NSCalendars" if key.startswith("NSCalendars") else key[:12]
            if not any(k == key or k.startswith(family) for k in self.usage):
                managed = (self.expo or self.expo_dynamic) and not self.facts.get("xcode_project")
                self.add("fix" if managed else "blocker", "purpose texts", "ios", f"{key} is missing although something here seems to need it",
                         "Asking for a protected resource without its text ends the app and stops the upload or the review." + (" In an Expo project the plug-in may add a default text: too general for Apple." if managed else ""),
                         "Add the text, or confirm that this library never asks for that resource.", source, where, "likely")
        trackers = [s for s in self.found if s["tracking"] == "likely"]
        maybe = [s for s in self.found if s["tracking"] == "depends"]
        prompt = "NSUserTrackingUsageDescription" in self.usage
        upi = "https://developer.apple.com/support/user-privacy-and-data-use/"
        if trackers and not prompt:
            self.add("blocker", "tracking", "ios", "Advertising or attribution code without the tracking prompt: " + ", ".join(s["name"] for s in trackers),
                     "Apple counts such code as tracking even if you do not use it for ads, and it answers to you. Tracking needs the system prompt.",
                     "Best for most startups: remove it. Otherwise add the prompt and its text, your own consent before it, and say 'used to track you' in the privacy details.", upi, [f for s in trackers for f in s["files"]], "likely")
        elif prompt and not trackers:
            self.add("question", "tracking", "ios", "A tracking text without any known tracking code", "A prompt without a reason confuses the reviewer and lowers trust.", "Find out who asks. Remove it if nobody tracks.", upi, [r for r, _ in self.usage["NSUserTrackingUsageDescription"]])
        if maybe:
            self.add("question", "tracking", "ios", "May be tracking, depending on settings: " + ", ".join(s["name"] for s in maybe), "The answer is in the settings of each service, not in the project.", "Open each service, look for data sharing with ad products, and write the answer into the data worksheet.", upi, [f for s in maybe for f in s["files"]], "likely")
        self.judge_manifests(trackers)
        guide = self.rules["ios_background_source"]
        for mode, places in sorted(self.modes.items()):
            text = self.rules["ios_background_modes"].get(mode, "Not in the table of this script: look it up at Apple.")
            self.add("question", "background", "ios", f"Background mode: {mode}", "Apple 2.5.4: background services only for their purpose. " + text, "Name the feature that needs it in the review notes, or remove the mode.", guide, places)
        for key, places in sorted(self.entitlements.items()):
            if key in self.rules["ios_entitlements"]:
                self.add("question", "entitlements", "ios", f"Entitlement: {key}", self.rules["ios_entitlements"][key], "Confirm the approval and say in the review notes what it is for.", GUIDE, [p for p, _ in places])
        for rel, data, _ in self.plists:
            ats = data.get("NSAppTransportSecurity")
            if isinstance(ats, dict) and ats.get("NSAllowsArbitraryLoads") is True:
                self.add("fix", "network", "ios", "Unencrypted connections are allowed everywhere (NSAllowsArbitraryLoads)", "It switches off a protection of the system, and your privacy forms probably say that data is encrypted.", "Remove it. If one host truly has no HTTPS, allow only that one.", "https://developer.apple.com/documentation/bundleresources/information-property-list/nsapptransportsecurity", [rel])
        known = [d["ITSAppUsesNonExemptEncryption"] for _, d, _ in self.plists if "ITSAppUsesNonExemptEncryption" in d] + ([self.facts["encryption"]] if "encryption" in self.facts else [])
        if not known:
            self.add("note", "encryption", "ios", "No answer on encryption in the project (ITSAppUsesNonExemptEncryption)", "App Store Connect then asks at every upload.", "Work out the answer once with the encryption section of references/accounts-testing-release.md and set the key. A wrong 'no' is your risk.", "https://developer.apple.com/help/app-store-connect/manage-app-information/overview-of-export-compliance/", [])

    def judge_manifests(self, trackers):
        docs = "https://developer.apple.com/documentation/bundleresources/privacy-manifest-files"
        reasons = "https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api"
        packages = [p for p in self.rules["required_reason_packages"] if p in self.packages]
        declared = {}
        for rel, data in self.privacy:
            for item in (data or {}).get("NSPrivacyAccessedAPITypes") or []:
                if isinstance(item, dict):
                    name = str(item.get("NSPrivacyAccessedAPIType"))
                    declared.setdefault(name, []).extend(item.get("NSPrivacyAccessedAPITypeReasons") or [])
                    if not item.get("NSPrivacyAccessedAPITypeReasons"):
                        self.add("blocker", "privacy manifest", "ios", f"No reason given for {name}", "Each listed API type needs at least one approved reason code.", "Pick the reason that is true from Apple's list.", reasons, [rel])
            if data and data.get("NSPrivacyTracking") is True and not data.get("NSPrivacyTrackingDomains"):
                self.add("fix", "privacy manifest", "ios", "Tracking is declared without tracking domains", "Apple asks for the list when tracking is true.", "Add the domains or set tracking to false if nothing tracks.", docs, [rel])
            if data and data.get("NSPrivacyTracking") is False and trackers:
                self.add("question", "privacy manifest", "ios", "The app's manifest says no tracking, but advertising or attribution code is there", "The manifests of the libraries, yours and the store form must tell the same story.", "Check each library's manifest and settings.", docs, [rel])
        if not self.privacy:
            hard = bool(self.reasons_in_code)
            self.add("blocker" if hard else "fix", "privacy manifest", "ios", "No privacy manifest (PrivacyInfo.xcprivacy) in the project",
                     "App Store Connect does not accept apps that use the listed APIs without a stated reason." + (" Own code here uses: " + ", ".join(sorted(self.reasons_in_code)) + "." if hard else " Libraries here usually use one: " + ", ".join(packages[:5]) + "." if packages else " No use was found in own code, but libraries may use one."),
                     "Create the file, add it to the app target and list API types with reasons and the data you collect.", reasons, [w for v in self.reasons_in_code.values() for w in v[:2]], "likely")
        else:
            if all(d is not None for _, d in self.privacy):
                for name, where in sorted(self.reasons_in_code.items()):
                    if name not in declared:
                        self.add("blocker", "privacy manifest", "ios", f"{name} is used in own code but not in the manifest", "App Store Connect checks for this on upload.", "Add the type with the true reason code.", reasons, where, "likely")
            if self.facts.get("xcode_project") and not self.facts.get("manifest_in_project"):
                self.add("fix", "privacy manifest", "ios", "The manifest file is not mentioned in the Xcode project", "A file outside the app target is not shipped. Newer projects with synchronised folders include it without naming it.", "Check its target membership in Xcode.", docs, [r for r, _ in self.privacy], "likely")

    def judge_android(self):
        removed = self.facts.get("removed_permissions", set())
        for name, places in sorted(self.permissions.items()):
            if name in removed:
                continue
            base = re.sub(r"^(android\.permission\.|com\.google\.android\.gms\.permission\.|com\.android\.\w+\.permission\.)", "", name)
            for rule in self.rules["android_permissions"]:
                pattern = rule["permission"]
                if base == pattern or (pattern.endswith("*") and base.startswith(pattern[:-1])):
                    if base == "FOREGROUND_SERVICE":
                        break  # the typed permissions carry the declaration
                    level = "fix" if rule["level"] == "declare" else "question"
                    self.add(level, "permissions", "android", f"Permission: {base}", rule["why"], rule["do"], rule["source"], places)
                    break
        for rel, root, debug in self.manifests:
            app = root.find("application")
            if app is None or debug:
                continue
            if app.get(ANDROID + "debuggable", "").lower() == "true":
                self.add("blocker", "build", "android", "The app is marked debuggable", "Google Play does not take debuggable builds, and anyone could read the app's data.", "Remove the attribute. The build type sets it.", "https://developer.android.com/studio/publish/preparing", [rel])
            if app.get(ANDROID + "usesCleartextTraffic", "").lower() == "true":
                self.facts.setdefault("cleartext", []).append(f"{rel} (all addresses)")
        if self.facts.get("debuggable"):
            self.add("blocker", "build", "android", "The release build is debuggable", "Google Play does not take debuggable builds.", "Remove debuggable from the release type.", "https://developer.android.com/studio/publish/preparing", self.facts["debuggable"])
        if self.facts.get("debug_signing"):
            self.add("blocker", "build", "android", "The release build is signed with the debug key", "Google Play refuses builds signed with a debug key.", "Create an upload key, keep it safe with a second person, and use Play App Signing.", "https://developer.android.com/studio/publish/app-signing", self.facts["debug_signing"], "likely")
        if self.facts.get("cleartext"):
            self.add("fix", "network", "android", "Unencrypted traffic is allowed", "Anyone on the network can read or change it. The Data safety form asks whether data is encrypted in transit.", "Remove it or limit it to a debug configuration.", "https://developer.android.com/privacy-and-security/risks/cleartext-communications", self.facts["cleartext"])
        targets, minimum = self.facts.get("targetSdk", []), self.options.android_target
        page = PLAY + "11926878"
        if minimum and targets and max(v for v, _ in targets) < minimum:
            self.add("blocker", "build", "android", f"Target API level {max(v for v, _ in targets)} is below {minimum}, the minimum you gave", "Google Play refuses new apps and updates below its minimum.", "Raise it, then test: new levels change how permissions and background work behave.", page, [r for _, r in targets])
        elif targets and not minimum:
            self.add("question", "build", "android", f"Target API level is {max(v for v, _ in targets)}. Is that still enough?", "The minimum rises about once a year.", "Read the current number on the page and run again with --android-target N.", page, [r for _, r in targets])
        elif not targets:
            self.add("question", "build", "android", "The target API level is not in the files", "The framework or a variable sets it (usual with Flutter, Expo and React Native).", "Read it from the built bundle and compare it with the page.", page, [])
        ads = [s for s in self.found if s["category"].startswith("advertising")]
        ad_id = "com.google.android.gms.permission.AD_ID"
        if ads and ad_id not in removed:
            self.add("fix", "privacy forms", "android", "Advertising code: declare the advertising ID and ads", "Play Console asks separately about ads and the advertising ID, and the Data safety form must list device IDs.", "Answer both. Or remove the library.", PLAY + "10787469", [f for s in ads for f in s["files"]], "likely")

    def judge_both(self):
        stores = "both" if self.ios and self.android else "ios" if self.ios else "android"
        if self.unread:
            self.add("question", "files", stores, "Some project files could not be read", "What they contain is missing from this report, so silence about it means nothing.", "Open them by hand. A build problem is likely if they are broken.", "", self.unread)
        signin = [s for s in self.found if "sign-in" in s["category"]]
        if self.hits.get("account") or signin or self.hits.get("social_signin"):
            if not self.hits.get("deletion"):
                self.add("blocker", "account deletion", stores, "Accounts can be created, but no sign of deleting one in the app",
                         "Both stores ask for a way to delete the account inside the app. Google also wants a web page for people who removed the app.",
                         "Build it in the account settings, delete the data on the server and at vendors, and publish the page from assets/account-deletion-page.md.",
                         "https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion", self.hits.get("account", []) + [f for s in signin for f in s["files"]], "likely")
            else:
                self.add("question", "account deletion", stores, "Something about deleting an account is there. Does it really delete?", "Deactivating is not enough, and content of the person goes too.", "Test it with a throw-away account and look into the database, storage and vendors.",
                         "https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion", self.hits["deletion"])
        social = [s for s in self.found if "third-party sign-in" in s["category"] or s["name"] == "Meta SDK"]
        apple = "com.apple.developer.applesignin" in self.entitlements or self.hits.get("apple_signin") or any(
            n in self.packages for n in ("expo-apple-authentication", "sign_in_with_apple", "@invertase/react-native-apple-authentication", "@capacitor-community/apple-sign-in"))
        if self.ios and (social or self.hits.get("social_signin")) and not apple:
            self.add("blocker", "sign-in", "ios", "Third-party sign-in without a visible equivalent option",
                     "Apple 4.8: next to a social sign-in there must be one that takes only name and email, lets people hide the email and does not track for ads without consent. Sign in with Apple does this, others may.",
                     "Add such an option, or show in the review notes which exception applies (own accounts only, company or school accounts, electronic ID, client of that service).",
                     GUIDE + "#login-services", [f for s in social for f in s["files"]] + self.hits.get("social_signin", []), "likely")
        iap = [s for s in self.found if s["category"].startswith("in-app purchase")]
        own = [s for s in self.found if s["category"] == "own payment"]
        if own:
            self.add("question", "payments", stores, "Own payment code: " + ", ".join(s["name"] for s in own) + (" next to store billing" if iap else ", no store billing"),
                     "Goods and services used outside the app must not use store billing. Digital content and features must, unless you joined a programme for the EU, the US or another region.",
                     "Say for each thing sold whether it is used in the app. Then load references/payments-and-subscriptions.md.", GUIDE + "#payments", [f for s in own for f in s["files"]])
        if iap and self.ios and not self.hits.get("restore"):
            self.add("fix", "payments", "ios", "Purchases without a sign of 'Restore purchases'", "Apple 3.1.1 wants a way to restore what can be restored.", "Add it to the paywall and the settings.", GUIDE + "#in-app-purchase", [f for s in iap for f in s["files"]], "likely")
        ai = [s for s in self.found if s["category"] == "third-party AI"]
        if ai or self.hits.get("ai_host"):
            self.add("fix", "AI", stores, "Content goes to an AI company, called from the app", "Apple 5.1.2(i): say where personal data goes, third-party AI included, and get explicit permission first. Google wants a way to report bad AI output inside the app. A key in the app can be copied by anyone.",
                     "Call the model from your server, name the company on a screen before the first use, ask, and add 'Report this answer'.", GUIDE + "#data-use-and-sharing", self.hits.get("ai_host", []) + [f for s in ai for f in s["files"]])
        if self.hits.get("ugc"):
            missing = [w for w, k in (("report", "report"), ("block a person", "block")) if not self.hits.get(k)]
            if missing:
                self.add("question", "user content", stores, "People seem to post or chat, and no sign of: " + ", ".join(missing), "Both stores want filtering or moderation, reporting, blocking and a contact for apps with user content.", "If others can see what a person writes, build all four. If not, ignore this.", GUIDE + "#user-generated-content", self.hits["ugc"], "likely")
        if self.capacitor:
            cap = self.capacitor
            if cap["url"] and re.match(r"https?://(localhost|127\.|10\.|192\.168\.|172\.(1[6-9]|2\d|3[01])\.)", cap["url"]):
                self.add("blocker", "build", stores, "The app loads its pages from a development computer (server.url)", "It will be empty on every other phone.", "Remove server.url before the release build.", "https://capacitorjs.com/docs/config", [cap["file"]])
            elif cap["url"]:
                self.add("fix", "minimum functionality", stores, "The app is a frame around a website (server.url)", "Apple 4.2 refuses repackaged websites. Google refuses apps with too little function.", "Ship the pages inside the app and add something the browser cannot do. Or stay on the web: see references/app-or-web.md.", GUIDE + "#minimum-functionality", [cap["file"]])
            if cap["cleartext"]:
                self.add("fix", "network", stores, "Unencrypted traffic is allowed (server.cleartext)", "Anyone on the network can read or change it.", "Remove it from the release build.", "https://capacitorjs.com/docs/config", [cap["file"]])
            if cap["debugging"]:
                self.add("fix", "build", stores, "Web debugging is switched on for every build", "Anyone with a cable can look inside the running app.", "Remove webContentsDebuggingEnabled.", "https://capacitorjs.com/docs/config", [cap["file"]])
        if any(n.startswith(("com.google.androidbrowserhelper", "com.google.androidbrowserhelper:")) for n in self.packages):
            self.add("question", "minimum functionality", "android", "This is a web app shown through the browser (Trusted Web Activity)", "Allowed for your own site, if it is useful as an app. This form does not exist on the App Store.", "Check the asset links file on your domain and test without a network.", PLAY + "9898783", [])
        code = [s for s in self.found if s["category"] == "code updates"]
        if code:
            self.add("note", "updates", stores, "Code can be changed after review: " + ", ".join(self.packages_of(code)), "Useful for fixes. Apple 2.5.2 bars downloaded code that changes what the app does.", "Write down the rule: fixes yes, new features only through review.", GUIDE + "#software-requirements", [f for s in code for f in s["files"]])
        if self.hits.get("local_host"):
            self.add("fix", "build", stores, "Addresses of a development computer in the code", "A release that calls them looks broken to the reviewer.", "Make sure they are only used in development.", GUIDE + "#app-completeness", self.hits["local_host"])
        if self.hits.get("plain_http"):
            self.add("fix", "network", stores, "Addresses without encryption (http://) in the code", "Blocked by default on current systems, or readable by others.", "Use https. Ignore plain text links that only open the browser.", "https://developer.android.com/privacy-and-security/risks/cleartext-communications", self.hits["plain_http"], "likely")
        if self.hits.get("placeholder"):
            self.add("fix", "completeness", stores, "Placeholder text or 'coming soon'", "Apple 2.1: placeholder content and unfinished parts are refused.", "Remove the unfinished part.", GUIDE + "#app-completeness", self.hits["placeholder"])

    @staticmethod
    def packages_of(sdks):
        return [n for s in sdks for n in s["matched"]]

    def blind(self):
        lines = ["What the app really sends: only a network recording shows it. Settings inside each SDK's console are not in the project.",
                 "Permissions, code and manifests that libraries add when the app is built. Check the merged Android manifest and Xcode's privacy report.",
                 "Anything on your server: whether deletion deletes, whether moderation is done, whether the demo account works.",
                 "The answers already given in App Store Connect and Play Console.",
                 "Whether a purpose text or a listing is true. A person compares them with the app."]
        if self.expo or self.expo_dynamic:
            lines.insert(1, "What Expo writes into the native projects when it builds. Run a prebuild into a copy and scan that too.")
        if self.expo_dynamic:
            lines.insert(1, "Values worked out by app.config code: only plain texts were read.")
        if not self.ios:
            lines.append("iOS: no iOS files found.")
        if not self.android:
            lines.append("Android: no Android files found.")
        if self.truncated:
            lines.append("The project is large: not every file was read.")
        return lines

    def result(self):
        facts = {"bundle ids": self.facts.get("bundle_ids"), "ios deployment target": self.facts.get("ios_deployment_target"),
                 "target api level": sorted({v for v, _ in self.facts.get("targetSdk", [])}), "min api level": sorted({v for v, _ in self.facts.get("minSdk", [])}),
                 "ios purpose keys": sorted(self.usage), "android permissions": sorted(set(self.permissions) - self.facts.get("removed_permissions", set())),
                 "rating prompt": bool(self.hits.get("review_prompt")) or None}
        return {"scanned": os.path.basename(os.path.abspath(self.root)), "date": datetime.date.today().isoformat(), "rules_checked": self.rules["checked"],
                "platforms": [p for p, on in (("ios", self.ios), ("android", self.android)) if on],
                "counts": {level: sum(f["level"] == level for f in self.findings) for level in LEVELS},
                "facts": {k: v for k, v in facts.items() if v}, "findings": self.findings, "sdks": self.found,
                "not_read": self.unread, "cannot_see": self.blind()}


def as_text(data):
    out = [f"# Store scan: {short(data['scanned'])}", "", f"{data['date']}. Platforms: {', '.join(data['platforms']) or 'none found'}. Rules checked {data['rules_checked']}: read the linked page before you act.",
           "Findings: " + ", ".join(f"{n} {level}" for level, n in data["counts"].items()) + ".", ""]
    heads = {"blocker": "Blockers", "fix": "To fix or declare", "question": "Questions the files cannot answer", "note": "Notes"}
    for level in LEVELS:
        rows = [f for f in data["findings"] if f["level"] == level]
        if rows:
            out += [f"## {heads[level]}", ""]
            for f in rows:
                out += [f"- **{f['title']}** [{f['platform']}, {f['certainty']}]", f"  Why: {f['why']}", f"  Do: {f['do']}"] + ([f"  Source: {f['source']}"] if f["source"] else [])
                if f["evidence"]:
                    out.append("  Where: " + "; ".join(f["evidence"]))
            out.append("")
    if data["sdks"]:
        out += ["## Libraries and the privacy forms", "", "A first guess. Confirm each row in the maker's own disclosure page and in the settings.", "",
                "| Library | Kind | Tracking (Apple) | Apple privacy details | Google Data safety | Note |", "|---|---|---|---|---|---|"]
        out += [f"| {s['name']} | {s['category']} | {s['tracking']} | {'; '.join(s['apple_data']) or '-'} | {'; '.join(s['play_data']) or '-'} | {s.get('note', '')} |" for s in data["sdks"]]
        out.append("")
    if data["facts"]:
        out += ["## Facts read", ""] + [f"- {k}: {', '.join(map(str, v)) if isinstance(v, list) else v}" for k, v in data["facts"].items()] + [""]
    if data["not_read"]:
        out += ["## Files that could not be read", ""] + [f"- {x}" for x in data["not_read"]] + [""]
    out += ["## What this scan cannot see", ""] + [f"- {x}" for x in data["cannot_see"]]
    return "\n".join(out) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", help="project folder")
    parser.add_argument("--android-target", type=int, metavar="N", help="the minimum target API level you read today on Google's page")
    parser.add_argument("--format", choices=["text", "json"], default="text", help="text is Markdown")
    parser.add_argument("--out", metavar="FILE", help="write to a file instead of the screen")
    parser.add_argument("--fail-on", choices=LEVELS[:3], help="exit with 1 if there is a finding of this level or worse")
    options = parser.parse_args()
    if not os.path.isdir(options.path):
        parser.error(f"not a folder: {options.path}")
    if options.android_target is not None and not 1 <= options.android_target <= 200:
        parser.error("--android-target: an API level such as the one on Google's page")
    try:
        with open(os.path.join(HERE, "scan_rules.json"), encoding="utf-8") as handle:
            rules = json.load(handle)
    except (OSError, ValueError) as error:
        parser.error(f"scan_rules.json: {error}")
    scan = Scan(options.path, rules, options)
    scan.walk()
    scan.load()
    scan.judge()
    data = scan.result()
    if not data["platforms"]:
        print("No mobile project found here. Point the script at the folder with app.json, pubspec.yaml, ios/ or android/.", file=sys.stderr)
        return 2
    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n" if options.format == "json" else as_text(data)
    if options.out:
        try:
            with open(options.out, "w", encoding="utf-8") as handle:
                handle.write(text)
        except OSError as error:
            parser.error(f"--out: {error.strerror}")
        print(f"Written: {options.out}. " + ", ".join(f"{n} {level}" for level, n in data["counts"].items()))
    else:
        sys.stdout.write(text)
    if options.fail_on:
        return int(any(data["counts"][level] for level in LEVELS[:LEVELS.index(options.fail_on) + 1]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
