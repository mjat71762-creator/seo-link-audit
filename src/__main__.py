import asyncio
from urllib.parse import urljoin, urlparse
import requests
from bs4 import BeautifulSoup
from apify import Actor

def scan_page(url: str) -> dict:
    resp = requests.get(url, timeout=15, headers={"User-Agent": "Mozilla/5.0"})
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    host = urlparse(url).netloc

    meta = soup.find("meta", attrs={"name": "description"})
    internal, external = [], []
    for a in soup.find_all("a", href=True):
        full = urljoin(url, a["href"])
        if urlparse(full).netloc == host:
            internal.append(full)
        elif full.startswith(("http://", "https://")):
            external.append(full)

    return {
        "url": url,
        "status": resp.status_code,
        "title": soup.title.string.strip() if soup.title and soup.title.string else "",
        "description": meta["content"].strip() if meta and meta.get("content") else "",
        "h1": [h.get_text(strip=True) for h in soup.find_all("h1")],
        "internal_links": sorted(set(internal)),
        "external_links": sorted(set(external)),
    }

async def main() -> None:
    async with Actor:
        actor_input = await Actor.get_input() or {}
        urls = actor_input.get("urls") or ["https://example.com"]
        for url in urls:
            try:
                await Actor.push_data(scan_page(url))
            except Exception as exc:
                await Actor.push_data({"url": url, "error": str(exc)})

if __name__ == "__main__":
    asyncio.run(main())
