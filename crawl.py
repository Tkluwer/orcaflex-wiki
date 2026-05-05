"""
OrcaFlex Documentation Crawler
Downloads raw HTML + assets from Orcina MadCap Flare WebHelp sites.
"""
import hashlib
import json
import os
import re
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urljoin, urlparse, urlunparse

import httpx
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).parent / "data"
RAW_DIR = BASE_DIR / "raw"
META_DIR = BASE_DIR / "metadata"

SITES = {
    "OrcFxAPI": "https://www.orcina.com/webhelp/OrcFxAPI/",
    "OrcaFlex": "https://www.orcina.com/webhelp/OrcaFlex/",
}

DELAY = 0.5  # seconds between requests
TIMEOUT = 10  # seconds per request
MAX_RETRIES = 3
BACKOFF_BASE = 2  # exponential backoff multiplier

# Asset URL patterns to capture
ASSET_ATTRS = [
    ("link", "href"),
    ("script", "src"),
    ("img", "src"),
    ("source", "src"),
    ("video", "src"),
    ("audio", "src"),
]

# Known MadCap Flare asset directories to capture
ASSET_DIRS = {"Content/", "Data/", "Skin/"}

client = httpx.Client(timeout=TIMEOUT, follow_redirects=True)


def strip_bom(text):
    """Strip UTF-8 BOM and double-encoded BOM from text."""
    text = text.lstrip("﻿")
    if not text.startswith("<"):
        idx = text.find("<")
        if idx > 0:
            text = text[idx:]
    return text


def parse_toc(xml_text, site_url, toc_url):
    """Walk a CatapultToc XML tree and extract all Link and Chunk references."""
    xml_text = strip_bom(xml_text)
    root = ET.fromstring(xml_text)
    links = []
    chunks = []
    for entry in root.iter("TocEntry"):
        link = entry.get("Link")
        if link:
            # TOC links like "/Content/html/Page.htm" are site-root-absolute.
            # Strip leading / so urljoin resolves against site_url base path.
            full = urljoin(site_url, link.lstrip("/"))
            links.append(full)
        chunk = entry.get("Chunk")
        if chunk:
            # Chunk references are relative to the TOC file's directory
            chunk_url = urljoin(toc_url, chunk)
            chunks.append(chunk_url)
    return links, chunks


def fetch_toc(toc_url, site_url):
    """Fetch and parse a TOC XML file, following chunk references."""
    print(f"  Fetching TOC: {toc_url}")
    resp = client.get(toc_url)
    resp.raise_for_status()
    xml_text = resp.text
    links, chunk_urls = parse_toc(xml_text, site_url, toc_url)
    for chunk_url in chunk_urls:
        print(f"  Fetching chunk: {chunk_url}")
        try:
            chunk_resp = client.get(chunk_url)
            chunk_resp.raise_for_status()
            chunk_links, sub_chunks = parse_toc(chunk_resp.text, site_url, chunk_url)
            links.extend(chunk_links)
            for sc in sub_chunks:
                print(f"  Fetching sub-chunk: {sc}")
                sc_resp = client.get(sc)
                sc_resp.raise_for_status()
                sc_links, _ = parse_toc(sc_resp.text, site_url, sc)
                links.extend(sc_links)
        except Exception as e:
            print(f"  WARNING: Failed to fetch chunk {chunk_url}: {e}")
    return links


def url_to_filename(url):
    """Generate a SHA1-based filename for a URL."""
    return hashlib.sha1(url.encode()).hexdigest() + ".html"


def extract_assets(html, page_url):
    """Extract asset URLs from an HTML page."""
    soup = BeautifulSoup(html, "html.parser")
    assets = set()
    for tag, attr in ASSET_ATTRS:
        for el in soup.find_all(tag):
            val = el.get(attr)
            if val:
                resolved = urljoin(page_url, val)
                assets.add(resolved)
    return assets


def is_same_scope(url, site_url):
    """Check if a URL is within the same site scope."""
    return url.startswith(site_url) and not url.endswith("/")


def is_asset_url(url, site_url):
    """Check if a URL is an asset (CSS, JS, images, etc.) for the site."""
    if not url.startswith(site_url):
        return False
    path = urlparse(url).path.lower()
    ext = os.path.splitext(path)[1]
    asset_exts = {".css", ".js", ".png", ".gif", ".jpg", ".jpeg", ".svg",
                  ".ico", ".woff", ".woff2", ".ttf", ".eot", ".xml",
                  ".mp4", ".webm", ".mp3", ".ogg", ".pdf", ".zip",
                  ".htm", ".html", ".json", ".txt", ".map"}
    if ext in asset_exts:
        return True
    # Also capture files in known asset directories without extensions
    for ad in ASSET_DIRS:
        if ad in url:
            return True
    return False


def asset_local_path(url, site_url):
    """Convert an asset URL to a local file path."""
    relative = url[len(site_url):]
    # Strip query strings and fragments
    relative = relative.split("?")[0].split("#")[0]
    if not relative:
        return None
    return "assets/" + relative


def download_with_retry(url, desc="page"):
    """Download a URL with retries and exponential backoff."""
    last_error = None
    for attempt in range(MAX_RETRIES):
        try:
            resp = client.get(url)
            resp.raise_for_status()
            return resp
        except Exception as e:
            last_error = e
            if attempt < MAX_RETRIES - 1:
                wait = BACKOFF_BASE ** (attempt + 1)
                print(f"    Retry {attempt + 1}/{MAX_RETRIES} for {desc} in {wait}s: {e}")
                time.sleep(wait)
    raise last_error


def crawl_site(site_name, site_url):
    """Crawl a single documentation site."""
    print(f"\n{'='*60}")
    print(f"Crawling {site_name}: {site_url}")
    print(f"{'='*60}")

    raw_site = RAW_DIR / site_name
    meta_site = META_DIR / site_name
    pages_dir = raw_site / "pages"
    pages_dir.mkdir(parents=True, exist_ok=True)
    meta_site.mkdir(parents=True, exist_ok=True)

    # Load resume state
    visited_path = meta_site / "visited.json"
    errors_path = meta_site / "errors.json"
    index_path = meta_site / "url_index.json"
    log_path = meta_site / "crawl_log.json"

    visited = set()
    if visited_path.exists():
        with open(visited_path, "r") as f:
            visited = set(json.load(f))
        print(f"Resuming: {len(visited)} pages already downloaded")

    url_index = {}
    if index_path.exists():
        with open(index_path, "r") as f:
            url_index = json.load(f)

    errors = []
    if errors_path.exists():
        with open(errors_path, "r") as f:
            errors = json.load(f)

    # Phase 1: Discover page URLs from TOC
    print("\nPhase 1: Discovering pages from TOC...")
    default_url = urljoin(site_url, "Default.xml")
    try:
        print(f"  Fetching Default.xml: {default_url}")
        resp = client.get(default_url)
        resp.raise_for_status()
        # Default.xml is an XML file that points to the TOC
        default_xml = strip_bom(resp.text)
        default_root = ET.fromstring(default_xml)
        toc_path = None
        for el in default_root.iter():
            if el.text and "Toc" in el.text:
                toc_path = el.text.strip()
                break
        if not toc_path:
            toc_path = "Data/Toc.xml"
        toc_url = urljoin(site_url, toc_path)
    except Exception as e:
        print(f"  WARNING: Could not parse Default.xml: {e}")
        toc_url = urljoin(site_url, "Data/Toc.xml")

    page_urls = fetch_toc(toc_url, site_url)
    print(f"  Discovered {len(page_urls)} pages from TOC")

    # Phase 2: Download pages
    print(f"\nPhase 2: Downloading pages...")
    asset_urls = set()
    stats = {"total": len(page_urls), "success": 0, "failed": 0, "skipped": 0,
             "assets": 0, "new_pages_discovered": 0}

    queue = list(page_urls)
    seen_pages = set(page_urls)
    page_index = 0

    while page_index < len(queue):
        url = queue[page_index]
        page_index += 1

        if url in visited:
            stats["skipped"] += 1
            continue

        filename = url_to_filename(url)
        print(f"  [{page_index}/{len(queue)}] {url}")

        try:
            resp = download_with_retry(url, desc=os.path.basename(urlparse(url).path))
            html = resp.text

            # Save page
            page_path = pages_dir / filename
            with open(page_path, "w", encoding="utf-8") as f:
                f.write(html)

            # Extract assets
            assets = extract_assets(html, url)
            for a in assets:
                if is_asset_url(a, site_url) and a not in asset_urls:
                    asset_urls.add(a)

            # Extract cross-links to discover additional pages
            soup = BeautifulSoup(html, "html.parser")
            for a_tag in soup.find_all("a"):
                href = a_tag.get("href")
                if href:
                    resolved = urljoin(url, href)
                    # Strip fragment
                    resolved = resolved.split("#")[0]
                    if (is_same_scope(resolved, site_url) and
                            not is_asset_url(resolved, site_url) and
                            resolved not in seen_pages):
                        seen_pages.add(resolved)
                        queue.append(resolved)
                        stats["new_pages_discovered"] += 1

            visited.add(url)
            url_index[url] = f"pages/{filename}"
            stats["success"] += 1
            time.sleep(DELAY)

        except Exception as e:
            error_msg = str(e)
            print(f"    ERROR: {error_msg}")
            errors.append({"url": url, "error": error_msg, "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S")})
            stats["failed"] += 1

        # Periodic saves
        if stats["success"] % 50 == 0:
            _save_state(visited_path, visited, index_path, url_index,
                        errors_path, errors, log_path, stats)

    print(f"\n  Pages: {stats['success']} downloaded, {stats['skipped']} skipped, "
          f"{stats['failed']} failed, {stats['new_pages_discovered']} new discovered")

    # Phase 3: Download assets
    print(f"\nPhase 3: Downloading {len(asset_urls)} unique assets...")
    asset_count = 0
    for a_url in sorted(asset_urls):
        local = asset_local_path(a_url, site_url)
        if not local:
            continue
        a_path = raw_site / local
        if a_path.exists():
            asset_count += 1
            continue
        a_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            print(f"  [{asset_count + 1}/{len(asset_urls)}] {local}")
            a_resp = download_with_retry(a_url, desc="asset")
            with open(a_path, "wb") as f:
                f.write(a_resp.content)
            asset_count += 1
            time.sleep(0.1)
        except Exception as e:
            errors.append({"url": a_url, "error": str(e),
                          "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S")})

    stats["assets"] = asset_count
    print(f"  Downloaded {asset_count} assets")

    # Final save
    _save_state(visited_path, visited, index_path, url_index,
                errors_path, errors, log_path, stats)

    print(f"\n{site_name} complete: {stats}")
    return stats


def _save_state(visited_path, visited, index_path, url_index,
                errors_path, errors, log_path, stats):
    with open(visited_path, "w") as f:
        json.dump(sorted(visited), f, indent=2)
    with open(index_path, "w") as f:
        json.dump(url_index, f, indent=2)
    with open(errors_path, "w") as f:
        json.dump(errors, f, indent=2)
    with open(log_path, "w") as f:
        json.dump(stats, f, indent=2)


def main():
    print("OrcaFlex Documentation Crawler")
    print("==============================")
    start_time = time.time()

    all_stats = {}
    for site_name, site_url in SITES.items():
        stats = crawl_site(site_name, site_url)
        all_stats[site_name] = stats

    elapsed = time.time() - start_time
    print(f"\n{'='*60}")
    print(f"Crawl complete in {elapsed:.1f}s ({elapsed/60:.1f}m)")
    for name, s in all_stats.items():
        print(f"  {name}: {s['success']} pages, {s['failed']} failed, "
              f"{s['skipped']} skipped, {s['assets']} assets")
    print(f"\nOutput: {BASE_DIR}")


if __name__ == "__main__":
    main()
