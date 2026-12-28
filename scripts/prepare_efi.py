#!/usr/bin/env python3
"""Stage a private OpenCore tree for review. Only explicit release or rename options contact GitHub."""
import argparse
import hashlib
import pathlib
import plistlib
import re
import shutil
import sys
import subprocess
import tempfile
import zipfile

Path = pathlib.Path
OWNER = "x3no-eu"
NAME = "GF75-Afterglow"
REPO_ID = 1368501055
TAG = "v1.1.0"
ARCHIVE = "Afterglow-OpenCore-1.1.0.zip"
NOTES = """OpenCore template for MSI GF75 Thin 10UEK-038XPL.
Generate your own SystemSerialNumber, MLB, SystemUUID and ROM before use.
Check config.plist with ocvalidate from the matching OpenCore release.
Keep the existing Microsoft folder on the ESP. Never replace the complete ESP.
macOS-installed audio, Wi-Fi patches and experimental NVIDIA drivers are separate.
Review boot arguments and reduced security settings before testing on USB.
No boot test has been performed on the sanitized archive.
"""

def require(ok, message):
    if not ok:
        raise ValueError(message)

def clean(config):
    platform = config["PlatformInfo"]
    require(platform.get("Automatic") is True, "Manual SMBIOS needs private review")
    generic = platform["Generic"]
    require(generic.get("SystemProductName"), "Missing SMBIOS model")
    secrets = []
    for key in ("MLB", "SystemSerialNumber", "SystemUUID", "ROM"):
        value = generic.get(key)
        if isinstance(value, bytes) and any(value):
            secrets.extend([value, value.hex().encode(), value.hex(":").encode()])
        elif isinstance(value, str) and len(value) >= 6:
            secrets.append(value.encode())
        generic[key] = bytes(6) if key == "ROM" else ""
    for key in ("DataHub", "PlatformNVRAM", "SMBIOS"):
        platform.pop(key, None)
    security = config["Misc"]["Security"]
    require(security.get("Vault") == "Optional", "Signed vault requires separate handling")
    require(not security.get("EnablePassword"), "Password-protected configuration")
    for key in ("PasswordHash", "PasswordSalt"):
        security[key] = b""
    def inspect(obj):
        if isinstance(obj, dict):
            for key, value in obj.items():
                if key.lower() in {"mlb","rom","systemuuid","systemserialnumber","system-id",
                                  "serial-number","board-serial-number","uuid","systemserial",
                                  "boardserialnumber","chassisserialnumber","ssid","password",
                                  "networkpassword","wifipassword","appletokens"} and value:
                    if key == "ROM" and value == bytes(6):
                        continue
                    raise ValueError("Private field requires review: " + key)
                inspect(value)
        elif isinstance(obj, list):
            for item in obj:
                inspect(item)
        elif isinstance(obj, (bytes, str)):
            scan(obj.encode() if isinstance(obj, str) else obj, secrets)
    inspect(config)
    return secrets

def scan(data, secrets):
    lower = data.lower()
    for secret in secrets:
        require(secret.lower() not in lower, "Identifier copied outside PlatformInfo")
    if not data.startswith((b"MZ",b"\xcf\xfa\xed\xfe",b"\xca\xfe\xba\xbe")):
        require(not re.search(rb"/users/[^/\s]+/|-----begin [^\n]*private key|[\w.+-]+@[\w.-]+\.[a-z]{2,}|(?:[\da-f]{2}:){5}[\da-f]{2}",lower), "Personal data pattern found")

def collect(src):
    require(src.is_dir() and not src.is_symlink(), "Select the real EFI directory")
    for path in src.rglob("*"):
        require(not path.is_symlink(), "Symlink requires review")
    oc = src / "OC"
    cfg = plistlib.loads((oc / "config.plist").read_bytes())
    secrets = clean(cfg)
    files = {"OC/config.plist": plistlib.dumps(cfg, sort_keys=False)}
    def add(path):
        require(path.is_file() and src.resolve() in path.resolve().parents, "Missing or external file: "+path.name)
        rel = path.relative_to(src).as_posix()
        require(".." not in path.relative_to(src).parts and re.fullmatch(r"[a-zA-Z0-9_+. @()/-]+",rel), "Unexpected path")
        data = path.read_bytes()
        if path.suffix.lower() == ".efi":
            require(data.startswith(b"MZ"), "Invalid EFI executable")
            require("bootmgfw.efi".encode("utf-16le") not in data.lower() and
                    "windows boot manager".encode("utf-16le") not in data.lower(), "Windows loader found")
        if path.suffix.lower() == ".plist":
            plist = plistlib.loads(data)
            data = plistlib.dumps(plist,sort_keys=False)
            require(not re.search(rb"<key>(ssid|password|wificonfig|networks)</key>",data.lower()), "Review Wi-Fi configuration")
        try:
            scan(data, secrets)
        except ValueError as exc:
            raise ValueError(rel + ": " + str(exc)) from exc
        files[rel] = data
    add(src / "BOOT" / "BOOTx64.efi")
    add(oc / "OpenCore.efi")
    for section, group, folder, ext in [("ACPI","Add","ACPI",".aml"),("UEFI","Drivers","Drivers",".efi"),("Misc","Tools","Tools",".efi")]:
        for entry in cfg[section][group]:
            if entry.get("Enabled"):
                name = entry["Path"].replace(chr(92),"/")
                require(re.fullmatch(r"[\w.+ -]+", name) and name.lower().endswith(ext),"Unexpected driver or ACPI path")
                add(oc / folder / name)
    for kext in cfg["Kernel"]["Add"]:
        if not kext.get("Enabled"):
            continue
        bundle = kext["BundlePath"].replace(chr(92),"/")
        require(re.fullmatch(r"[\w.+ -]+\.kext(?:/Contents/PlugIns/[\w.+ -]+\.kext)*",bundle,re.I),"Unexpected bundle path")
        root = oc / "Kexts" / bundle
        for key in ("PlistPath","ExecutablePath"):
            name = kext[key].replace(chr(92),"/")
            if name:
                require(name == "Contents/Info.plist" or re.fullmatch(r"Contents/MacOS/[\w.+ -]+",name),"Unexpected kext content")
                add(root / name)
        resources = root / "Contents" / "Resources"
        require(not resources.exists() or not any(resources.iterdir()), "Manual resource review needed: "+bundle)
    for item in (oc / "Resources").rglob("*"):
        if item.is_file() and not item.name.startswith(".") and item.suffix.lower() in {".icns",".lbl",".l2x",".png",".wav",".mp3",".hex",".bin",".binfont",".ttf"}:
            add(item)
    return files

def stage(src, destination):
    files = collect(src)
    destination.mkdir(mode=0o700,parents=True,exist_ok=True)
    with zipfile.ZipFile(destination / ARCHIVE,"x",compression=zipfile.ZIP_DEFLATED) as z:
        for name, data in sorted(files.items()):
            z.writestr("EFI/"+name,data)
        z.writestr("README.txt",NOTES)
    with zipfile.ZipFile(destination / ARCHIVE) as z:
        require(z.testzip() is None,"Bad ZIP")
    return files

def gh(*args):
    return subprocess.check_output(["gh",*args],text=True).strip()

def rename():
    require(shutil.which("gh"), "Install GitHub CLI and sign in with gh auth login")
    repo = gh("api", "repositories/"+str(REPO_ID), "--jq", ".full_name")
    require(repo in {OWNER+"/"+NAME,OWNER+"/msi-gf75-i7-10750h-opencore-1-0-7"}, "Repository changed")
    if repo != OWNER+"/"+NAME:
        gh("repo","rename",NAME,"--repo",repo,"--yes")
    repo = OWNER+"/"+NAME
    require(gh("api","repos/"+repo,"--jq",".id") == str(REPO_ID), "Check repository identity")
    print("https://github.com/"+repo)
    return repo

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source",type=Path,default=Path.home()/"EFI")
    parser.add_argument("--publish",action="store_true",help="Review locally, rename and publish on GitHub")
    parser.add_argument("--rename-only",action="store_true")
    args = parser.parse_args()
    if args.rename_only:
        rename()
        return
    parent = Path(tempfile.mkdtemp(prefix="Afterglow-",dir=Path.home()))
    files = stage(args.source,parent)
    archive = parent / ARCHIVE
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    checksum = parent / "SHA256SUMS"
    checksum.write_text(digest+"  "+ARCHIVE+"\n")
    for item in sorted(files):
        print(item)
    print("Local archive:",archive)
    print(NOTES)
    if not args.publish:
        return
    require(sys.stdin.isatty(),"Run interactively for review")
    review = parent / "Review"
    with zipfile.ZipFile(archive) as z:
        z.extractall(review)
    if sys.platform == "darwin":
        subprocess.run(["open",str(review)],check=False)
    print("Sprawdź kopię w Review, w tym config.plist, ścieżki, zasoby i prawa do udostępniania.")
    print("Publikacja dotyczy oryginalnego ZIP. Zmiany w Review nie zmienią paczki.")
    if input("Aby zmienić nazwę repo i publicznie wydać ZIP, wpisz PUBLIKUJ: ") != "PUBLIKUJ":
        return
    require(hashlib.sha256(archive.read_bytes()).hexdigest()==digest,"Archive changed")
    repo = rename()
    print(gh("release","create",TAG,str(archive),str(checksum),"--repo",repo,"--target","main",
             "--title","GF75 Afterglow 1.1.0 · OpenCore template","--notes",NOTES))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as err:
        raise SystemExit(str(err))
