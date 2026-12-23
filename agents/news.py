import xml.etree.ElementTree as ET
from common import fetch, save
FEEDS = {"BBC World": "https://feeds.bbci.co.uk/news/world/rss.xml",
         "Balkan Insight": "https://balkaninsight.com/feed/"}
items, ok = [], True
for source, url in FEEDS.items():
    try:
        found = ET.fromstring(fetch(url)).findall(".//item")[:8]
        items += [{"title": i.findtext("title", "").strip(), "url": i.findtext("link", "").strip(),
                   "note": source} for i in found]
    except Exception as e:
        ok = False
        print(f"{source} failed: {e}")
save("news", items, ok)
