"""
Pocket Postcard v0.1 — MiniMax image generation test runner.

Reads a compiled prompt (string or file) and calls the MiniMax image-01 API
to render a postcard. Supports an optional reference image URL for subject
preservation (image-to-image via subject_reference).

API key is read from, in priority order:
  1. environment variable MINIMAX_API_KEY
  2. a .env file in the project root (line: MINIMAX_API_KEY=...)

Usage:
  python tools/test_minimax.py --prompt "A vertical 2:3 postcard..."
  python tools/test_minimax.py --prompt-file my_prompt.txt --ar 2:3 --n 2
  python tools/test_minimax.py --prompt-file p.txt --ref https://.../photo.jpg

Never commit your .env. It is gitignored.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import urllib.request
from pathlib import Path

API_URL = "https://api.minimaxi.com/v1/image_generation"
ROOT = Path(__file__).resolve().parent.parent


def load_api_key() -> str:
    key = os.environ.get("MINIMAX_API_KEY")
    if key:
        return key.strip()
    env_file = ROOT / ".env"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("MINIMAX_API_KEY="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    sys.exit("ERROR: MINIMAX_API_KEY not found. Set env var or create .env with MINIMAX_API_KEY=...")


def generate(prompt: str, api_key: str, aspect_ratio: str, n: int,
             ref_url: str | None = None, response_format: str = "url",
             optimize: bool = True) -> dict:
    payload = {
        "model": "image-01",
        "prompt": prompt,
        "aspect_ratio": aspect_ratio,
        "response_format": response_format,
        "n": n,
        "prompt_optimizer": optimize,
    }
    if ref_url:
        payload["subject_reference"] = [{"type": "character", "image_file": ref_url}]

    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        API_URL,
        data=data,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        return json.loads(resp.read().decode("utf-8"))


def save_url_image(url: str, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url, timeout=120) as r:
        out_path.write_bytes(r.read())


def save_base64_image(b64: str, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(base64.b64decode(b64))


def main() -> None:
    ap = argparse.ArgumentParser(description="Pocket Postcard v0.1 MiniMax test runner")
    ap.add_argument("--prompt", help="inline prompt text")
    ap.add_argument("--prompt-file", help="read prompt from a text file")
    ap.add_argument("--ar", default="3:2",
                    choices=["1:1", "16:9", "4:3", "3:2", "2:3", "3:4", "9:16", "21:9"],
                    help="aspect ratio (default 3:2 landscape postcard)")
    ap.add_argument("--n", type=int, default=1, help="number of images (1-9)")
    ap.add_argument("--ref", help="reference image URL for subject preservation")
    ap.add_argument("--format", default="url", choices=["url", "base64"])
    ap.add_argument("--no-optimize", action="store_true",
                    help="disable prompt_optimizer (recommended for image-to-image fidelity)")
    ap.add_argument("--out", default=str(ROOT / "examples"), help="output directory")
    ap.add_argument("--name", default="postcard", help="output file base name")
    args = ap.parse_args()

    if not args.prompt and not args.prompt_file:
        sys.exit("ERROR: provide --prompt or --prompt-file")

    if args.prompt:
        prompt = args.prompt
    else:
        prompt = Path(args.prompt_file).read_text(encoding="utf-8").strip()

    print(f"[prompt] {len(prompt)} chars | ar={args.ar} | n={args.n} | ref={'yes' if args.ref else 'no'}")
    print("[prompt text]\n" + prompt + "\n")

    api_key = load_api_key()
    result = generate(prompt, api_key, args.ar, args.n, args.ref, args.format,
                      optimize=not args.no_optimize)

    base_resp = result.get("base_resp", {})
    if base_resp.get("status_code", 0) != 0:
        sys.exit(f"API error: {base_resp.get('status_msg')} (code {base_resp.get('status_code')})")

    data = result.get("data", {})
    out_dir = Path(args.out)
    saved = []

    if args.format == "url":
        urls = data.get("image_urls", [])
        for i, u in enumerate(urls):
            p = out_dir / f"{args.name}-{i+1}.png"
            save_url_image(u, p)
            saved.append(str(p))
    else:
        b64s = data.get("image_base64", [])
        for i, b in enumerate(b64s):
            p = out_dir / f"{args.name}-{i+1}.png"
            save_base64_image(b, p)
            saved.append(str(p))

    meta = result.get("metadata", {})
    print(f"[done] success={meta.get('success_count')} failed={meta.get('failed_count')}")
    for s in saved:
        print(f"  saved: {s}")


if __name__ == "__main__":
    main()
