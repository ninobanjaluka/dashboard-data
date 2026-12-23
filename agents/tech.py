from common import get_json, save

def hn():
    api = "https://hacker-news.firebaseio.com/v0"
    for i in get_json(f"{api}/topstories.json")[:12]:
        s = get_json(f"{api}/item/{i}.json")
        link = f"https://news.ycombinator.com/item?id={i}"
        yield {"title": s["title"], "url": s.get("url", link), "note": f"Hacker News, {s.get('score', 0)} points"}

def lobsters():
    for s in get_json("https://lobste.rs/hottest.json")[:6]:
        yield {"title": s["title"], "url": s["url"] or s["comments_url"], "note": "Lobsters"}

def devto():
    for s in get_json("https://dev.to/api/articles?top=1&per_page=6"):
        yield {"title": s["title"], "url": s["url"], "note": "dev.to"}

items, ok = [], True
for source in (hn, lobsters, devto):
    try:
        items += list(source())
    except Exception as e:
        ok = False
        print(f"{source.__name__} failed: {e}")
save("tech", items, ok)
