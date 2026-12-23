import html, re
from common import fetch, save

def clean(s):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", s)).split())

page = fetch("https://github.com/trending?since=daily").decode()
items = []
for block in re.findall(r"<article\b.*?</article>", page, re.S):
    repo = re.search(r"<h2.*?href=\"/([^\"]+)\"", block, re.S)
    if not repo:
        continue
    desc = re.search(r"<p\b[^>]*>(.*?)</p>", block, re.S)
    stars = re.search(r"([\d,]+)\s+stars today", block)
    note = [clean(desc.group(1))] if desc else []
    if stars:
        note.append(f"{stars.group(1)} stars today")
    items.append({"title": repo.group(1), "url": f"https://github.com/{repo.group(1)}",
                  "note": ". ".join(n.rstrip(".") for n in note)})
save("github", items[:15])
