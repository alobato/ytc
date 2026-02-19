# ytc

Simple CLI to extract comments from a YouTube video and print JSON to stdout.

> ⚠️ Note: this project uses the `youtube-comment-downloader` library, which extracts data without the official API.
> If YouTube changes the page, it may break. Use at your own risk.

---

## Installation (recommended: pipx)

### 1) Install pipx (macOS)
```bash
brew install pipx
pipx ensurepath
```

### 2) Install ytc from GitHub
```bash
pipx install git+https://github.com/YOURUSERNAME/ytc.git
```

Then:
```bash
ytc --help
```

---

## Alternative installation (pip)

```bash
pip install git+https://github.com/YOURUSERNAME/ytc.git
```

---

## Usage

### Passing only the ID
```bash
ytc Ih_KfEj0ITQ > comments.json
```

### Passing the URL
```bash
ytc "https://www.youtube.com/watch?v=Ih_KfEj0ITQ" --pretty | head
```

### Limit quantity
```bash
ytc Ih_KfEj0ITQ --limit 200 > comments_200.json
```

### Try to sort by most recent (if supported by the lib)
```bash
ytc Ih_KfEj0ITQ --recent --limit 200 > recent_200.json
```

---

## Output

The command prints JSON to stdout in this format:

```json
{
  "videoId": "...",
  "url": "...",
  "count": 123,
  "comments": [ ... ]
}
```

---

## Local development

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
ytc Ih_KfEj0ITQ --pretty | head
```

---

## License

MIT
