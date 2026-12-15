"""Read-only public artifact inventory. No package code is executed."""
from __future__ import annotations

import configparser
import email
import hashlib
import io
import json
from pathlib import Path
import tarfile
import urllib.parse
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[2]
PINS = {
    "0.2.0": ("0c7fcd1d7f54815a1b4a5b7e6cb56cc78320fbebbbb6f5b3b8ef1bd28ed2b17a", "54dcda2b5f2a10dd4b7117df08e6b7c73be3703e7989a0227629b33e258f7e5f"),
    "0.2.2": ("9b2ae36f6c8b73e6bd25fd3431b12b4d998d1636633be32e59bef131195556b0", "f01146d6a08c17d7822c1b89eb24e81f9fbefc286372382bbc8b86502b2548eb"),
    "0.3.0a3": ("ba67531d1093cf33a6b171dc06f7ecc7302ebdf9560faa6fb6cf08591f665741", "33bb994309a5b3597dc64ecee854c558c6dc9bb5bf67aedc41454f487629b9e7"),
}
BASE = "https://releases.rbekplatform.com/cli/stable/versions/0.2.2/"
CLI_PINS = {
    "install.sh": "99b6e9fb4a6032ed8e280690eae13948ded10c97957ee91221f23af9d4746b92",
    "rbek-cli-0.2.2.tar.gz": "29ac5919b796bd06639aa9b3e8ef777806ae5c580a06f3043f253c26f0c8786a",
}


def require(value, message):
    if not value:
        raise RuntimeError(message)


def fetch(url, host, limit):
    def allowed(value):
        p = urllib.parse.urlsplit(value)
        return p.scheme == "https" and p.netloc == host
    require(allowed(url), "Unexpected download origin")
    # Reject redirects before following them, not only after retrieval.
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *args, **kwargs):
            raise RuntimeError("Unexpected redirect")
    opener = urllib.request.build_opener(NoRedirect())
    with opener.open(url, timeout=60) as response:
        require(allowed(response.geturl()), "Unexpected final origin")
        data = response.read(limit + 1)
    require(len(data) <= limit, "Artifact exceeds inspection limit")
    return data


def verify(data, expected):
    require(hashlib.sha256(data).hexdigest() == expected, "Pinned SHA256 mismatch")


def identity(raw, version):
    meta = email.message_from_bytes(raw)
    require(meta["Name"].lower() == "rbek" and meta["Version"] == version, "Metadata identity mismatch")
    return {"requires_python": meta["Requires-Python"], "requires_dist_count": len(meta.get_all("Requires-Dist", []))}


def wheel_inventory(data, version):
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        members = archive.infolist()
        require(sum(m.file_size for m in members) <= 64 * 1024 * 1024, "Expanded wheel too large")
        names = archive.namelist()
        require(len(names) == len(set(names)), "Duplicate wheel member")
        meta = [n for n in names if n.endswith(".dist-info/METADATA")]
        require(len(meta) == 1, "Missing or ambiguous metadata")
        result = identity(archive.read(meta[0]), version)
        ep = [n for n in names if n.endswith(".dist-info/entry_points.txt")]
        require(len(ep) <= 1, "Ambiguous entry points")
        config = configparser.ConfigParser(interpolation=None)
        if ep:
            config.read_string(archive.read(ep[0]).decode("utf-8"))
        result.update(
            member_count=len(names),
            has_bootstrap=any(n.startswith("rbek_pypi/") for n in names),
            has_rbek=any(n.startswith("rbek/") for n in names),
            has_sdk=any(n.startswith("rbek/sdk/") or n == "rbek/sdk.py" for n in names),
            console_rbek=config.has_option("console_scripts", "rbek"),
            console_rbek_cli=config.has_option("console_scripts", "rbek-cli"),
        )
        if version == "0.2.0":
            matches = {}
            for name in ("rbek_pypi/__init__.py", "rbek_pypi/cli.py"):
                matches[name] = name in names and archive.read(name) == (ROOT / "src" / name).read_bytes()
            result["repository_bootstrap_byte_match"] = matches
            require(result["has_bootstrap"] and result["console_rbek"], "Historical bootstrap identity mismatch")
        if version == "0.3.0a3":
            require(result["has_rbek"], "SDK package missing")
        return result


def sdist_inventory(data, version):
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
        members = archive.getmembers()
        require(sum(m.size for m in members) <= 64 * 1024 * 1024, "Expanded sdist too large")
        metadata = [m for m in members if m.isfile() and m.name.count("/") == 1 and m.name.endswith("/PKG-INFO")]
        require(len(metadata) == 1, "Missing or ambiguous source metadata")
        result = identity(archive.extractfile(metadata[0]).read(), version)
        result["member_count"] = len(members)
        return result


def main():
    for version, pins in PINS.items():
        index = json.loads(fetch(f"https://pypi.org/pypi/rbek/{version}/json", "pypi.org", 2_000_000))
        require(index["info"]["name"].lower() == "rbek" and index["info"]["version"] == version, "Index identity mismatch")
        files = {f["filename"]: f for f in index["urls"]}
        expected = [f"rbek-{version}-py3-none-any.whl", f"rbek-{version}.tar.gz"]
        require(set(files) == set(expected), "Published file inventory changed")
        for filename, pin in zip(expected, pins, strict=True):
            entry = files[filename]
            require(entry["digests"]["sha256"] == pin, "Index digest changed")
            require(not entry.get("yanked", False), "Artifact yanked")
            data = fetch(entry["url"], "files.pythonhosted.org", 8_000_000)
            verify(data, pin)
            require(len(data) == entry["size"], "Size mismatch")
            result = wheel_inventory(data, version) if filename.endswith(".whl") else sdist_inventory(data, version)
            print("PYPI_ARTIFACT_PASS", filename, pin, json.dumps(result, sort_keys=True), flush=True)
    for name, pin in CLI_PINS.items():
        data = fetch(BASE + name, "releases.rbekplatform.com", 64 * 1024 * 1024)
        verify(data, pin)
        print("CLI_ARTIFACT_PASS", name, pin, flush=True)
    manifest = json.loads(fetch(BASE + "release.json", "releases.rbekplatform.com", 1_000_000))
    require(isinstance(manifest, dict), "Unexpected release manifest")
    manifest_text = json.dumps(manifest, sort_keys=True)
    require("0.2.2" in manifest_text and CLI_PINS["rbek-cli-0.2.2.tar.gz"] in manifest_text, "Manifest release or archive digest not found")
    print("CLI_MANIFEST_VERSION_AND_ARCHIVE_HASH_PRESENT=PASS")
    print("DISTRIBUTION_INVENTORY=PASS")
    print("PYPI_PACKAGE_EXECUTION=NO")
    print("PYPI_PUBLICATION=NO")


if __name__ == "__main__":
    main()
