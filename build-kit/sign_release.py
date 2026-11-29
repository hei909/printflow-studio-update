"""PrintFlow Studio — release signing (anti-tamper).

* integrity.json  : SHA-256 of every file of every module, written into ProductionHub/
* integrity.sig   : RSA-SHA256 signature of integrity.json made with Mr. Haii's PRIVATE key
* latest.json.sig : signature of the update info (version | url | size | sha256)

PrintFlow only opens modules whose files still match the signed list, and the updater only
installs an installer whose info carries a valid signature. The private key never goes into
the installer or GitHub: keep  keys/printflow_signing_private.pem  (or set PRINTFLOW_SIGNING_KEY).
"""
import os, re, json, hashlib, base64, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SKIP = {("ProductionHub", "integrity.json"), ("ProductionHub", "integrity.sig")}


def key_path():
    p = os.environ.get("PRINTFLOW_SIGNING_KEY") or os.path.join(HERE, "keys", "printflow_signing_private.pem")
    if not os.path.isfile(p):
        raise SystemExit("THIẾU KHÓA KÝ: không thấy %s — cần file khóa bí mật của Mr. Haii để đóng gói bản phát hành." % p)
    return p


def sign_bytes(data):
    with tempfile.NamedTemporaryFile(delete=False) as f:
        f.write(data); name = f.name
    try:
        sig = subprocess.run(["openssl", "dgst", "-sha256", "-sign", key_path(), name], capture_output=True, check=True).stdout
    finally:
        os.unlink(name)
    return base64.b64encode(sig).decode("ascii")


def extension_ids(folder):
    try:
        s = open(os.path.join(folder, "CSXS", "manifest.xml"), encoding="utf-8", errors="replace").read()
    except OSError:
        return []
    block = re.search(r"<ExtensionList>(.*?)</ExtensionList>", s, re.S)
    return re.findall(r'<Extension\s+Id="([^"]+)"', block.group(1) if block else s)


def write_integrity(ext_root, version):
    modules = {}
    for d in sorted(os.listdir(ext_root)):
        full = os.path.join(ext_root, d)
        if not os.path.isdir(full):
            continue
        files = {}
        for base, _, names in os.walk(full):
            for n in sorted(names):
                rel = os.path.relpath(os.path.join(base, n), full).replace(os.sep, "/")
                if (d, rel) in SKIP:
                    continue
                files[rel] = hashlib.sha256(open(os.path.join(base, n), "rb").read()).hexdigest()
        modules[d] = {"ids": extension_ids(full), "files": dict(sorted(files.items()))}
    doc = {"product": "PrintFlow Studio", "version": version, "signer": "Mr. Haii (In Thanh Dat)", "modules": modules}
    data = json.dumps(doc, ensure_ascii=False, indent=1, sort_keys=True).encode("utf-8")
    hub = os.path.join(ext_root, "ProductionHub")
    open(os.path.join(hub, "integrity.json"), "wb").write(data)
    open(os.path.join(hub, "integrity.sig"), "w").write(sign_bytes(data))
    return sum(len(m["files"]) for m in modules.values()), len(modules)


def update_payload(info):
    """The exact text the updater checks: changing any of these fields breaks the signature."""
    return "PrintFlowStudio|%s|%s|%s|%s" % (info["version"], info["url"], info["size"], info["sha256"].lower())


def sign_update(info):
    info["sig"] = sign_bytes(update_payload(info).encode("utf-8"))
    return info


if __name__ == "__main__":
    import sys
    n, m = write_integrity(sys.argv[1], sys.argv[2])
    print("signed %d files in %d modules" % (n, m))
