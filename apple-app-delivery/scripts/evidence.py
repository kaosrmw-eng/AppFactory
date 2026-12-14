"""Offline checklist helper for AppFactory. Never submits, publishes or sends data."""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.parse import urlsplit

HOSTS = ("Base44", "OpenAI Sites", "Existing host", "Other host")
PAGES = ("home", "how_to", "support", "privacy")
CHECKS = ("task_passed", "public_images_inspected", "signed_out_routes_verified",
          "contact_tested", "privacy_reconciled", "physical_demo_watched",
          "seven_answers_verified", "build_matched")
STEP = dict.fromkeys(("source", "image", "action", "result", "alt"), "")


def template():
    return {
        "app": "", "version": "", "build": "", "device_os": "",
        "platform": "", "host_name": "", "urls": dict.fromkeys(PAGES, ""),
        "steps": [dict(STEP) for _ in range(3)],
        "movie": "review.mp4", "notes": "review-notes.md",
        "checks": dict.fromkeys(CHECKS, False)
    }


def field(data, key):
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing text for {key}")
    return value.strip()


def file_in(root, name):
    path = (root / name).resolve()
    if not path.is_relative_to(root) or not path.is_file():
        raise ValueError(f"Expected a local file under the evidence directory: {name}")
    return path


def check(root, data):
    root = root.resolve()
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    for key in ("app", "version", "build", "device_os"):
        field(data, key)
    if data.get("platform") not in HOSTS:
        raise ValueError("Choose " + ", ".join(HOSTS))
    if data["platform"] == "Other host":
        field(data, "host_name")
    urls = data.get("urls")
    if not isinstance(urls, dict):
        raise ValueError("Missing urls")
    routes = set()
    for page in PAGES:
        url = field(urls, page)
        u = urlsplit(url)
        if u.scheme != "https" or not u.hostname or u.username is not None or any(c.isspace() for c in url):
            raise ValueError(f"Invalid public HTTPS URL for {page}")
        route = (u.netloc.lower(), u.path.rstrip("/"), u.query, u.fragment)
        if route in routes:
            raise ValueError(f"Duplicate destination for {page}")
        routes.add(route)
    steps = data.get("steps")
    if not isinstance(steps, list) or not steps:
        raise ValueError("Add the illustrated steps")
    images = set()
    for index, step in enumerate(steps, 1):
        if not isinstance(step, dict):
            raise ValueError(f"Invalid step {index}")
        for key in STEP:
            field(step, key)
        path = file_in(root, step["image"])
        raw = path.read_bytes()
        if not (raw.startswith(b"\x89PNG\r\n\x1a\n") or raw.startswith(b"\xff\xd8\xff")):
            raise ValueError(f"Expected PNG or JPEG for step {index}")
        digest = hashlib.sha256(raw).digest()
        if digest in images:
            raise ValueError(f"Repeated image for step {index}")
        images.add(digest)
    with file_in(root, field(data, "movie")).open("rb") as movie:
        if movie.read(12)[4:8] != b"ftyp":
            raise ValueError("Check the review movie container")
    if not file_in(root, field(data, "notes")).read_text(encoding="utf-8").strip():
        raise ValueError("Empty review notes")
    checks = data.get("checks")
    for key in CHECKS:
        if not isinstance(checks, dict) or checks.get(key) is not True:
            raise ValueError(f"Unverified: {key}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("init", "check"))
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    root = args.folder.expanduser().resolve()
    manifest = root / "evidence.json"
    try:
        if args.action == "init":
            root.mkdir(mode=0o700, parents=True, exist_ok=True)
            with manifest.open("x", encoding="utf-8") as out:
                json.dump(template(), out, indent=2)
                out.write("\n")
            print(f"Complete {manifest}. Platforms: " + ", ".join(HOSTS))
        else:
            check(root, json.loads(file_in(root, manifest.name).read_text(encoding="utf-8")))
            print("Local checklist complete. Live checks and authorization remain with the operator.")
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
