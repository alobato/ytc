import argparse
import json
import re
import sys
from urllib.parse import urlparse, parse_qs

from youtube_comment_downloader import YoutubeCommentDownloader


def extract_video_id(value: str) -> str:
    value = value.strip()

    # Se parece um ID e não é URL
    if re.fullmatch(r"[A-Za-z0-9_-]{6,}", value) and "youtube" not in value and "youtu.be" not in value:
        return value

    # Parse como URL
    u = urlparse(value)
    host = (u.netloc or "").lower()
    path = u.path or ""

    # youtu.be/<id>
    if "youtu.be" in host:
        vid = path.lstrip("/").split("/")[0]
        if vid:
            return vid

    # youtube.com/watch?v=<id>
    qs = parse_qs(u.query or "")
    if "v" in qs and qs["v"]:
        return qs["v"][0]

    # youtube.com/shorts/<id>
    m = re.search(r"/shorts/([^/?#]+)", path)
    if m:
        return m.group(1)

    # youtube.com/live/<id>
    m = re.search(r"/live/([^/?#]+)", path)
    if m:
        return m.group(1)

    raise ValueError("Não encontrei o videoId no argumento (passe ID ou URL).")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        prog="ytc",
        description="Extrai comentários de um vídeo do YouTube e imprime JSON no stdout."
    )
    ap.add_argument("video", help="Video ID (ex: Ih_KfEj0ITQ) ou URL.")
    ap.add_argument("--limit", type=int, default=None, help="Máximo de comentários (default: todos).")
    ap.add_argument("--pretty", action="store_true", help="JSON identado.")
    ap.add_argument("--recent", action="store_true", help="Tenta ordenar por mais recentes (se suportado).")
    args = ap.parse_args(argv)

    try:
        vid = extract_video_id(args.video)
    except Exception as e:
        print(f"Erro: {e}", file=sys.stderr)
        return 2

    url = f"https://www.youtube.com/watch?v={vid}"
    sort_by = 1 if args.recent else 0

    downloader = YoutubeCommentDownloader()
    comments = []

    try:
        it = downloader.get_comments_from_url(url, sort_by=sort_by)
    except TypeError:
        # fallback se a lib instalada não aceitar sort_by
        it = downloader.get_comments_from_url(url)

    count = 0
    for c in it:
        comments.append(c)
        count += 1
        if args.limit is not None and count >= args.limit:
            break

    payload = {
        "videoId": vid,
        "url": url,
        "count": len(comments),
        "comments": comments,
    }

    if args.pretty:
        json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
    else:
        json.dump(payload, sys.stdout, ensure_ascii=False, separators=(",", ":"))
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
