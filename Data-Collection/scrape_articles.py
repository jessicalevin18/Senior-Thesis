# Scrape the title, author, date and text of news articles from a list of URLs.
# Input:  a CSV with the columns "Source Name" and "URL"
# Output: a CSV with one row per article
#
# Command:
#   python3 scrape_articles.py urls.csv articles.csv

import csv
import json
import sys
import time
from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser

import requests
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

if len(sys.argv) != 3:
    sys.exit("Usage: python3 scrape_articles.py input.csv output.csv")
INPUT_FILE = sys.argv[1]
OUTPUT_FILE = sys.argv[2]

USER_AGENT = "Mozilla/5.0"
DELAY = 3          # seconds to wait between articles
MIN_CHARS = 800    # shorter than this = probably a paywall or the page didn't load

# paragraphs that start with these are links or ads, not article text
JUNK = ("leé también", "lee también", "te puede interesar", "suscribite",
        "suscríbete", "para disfrutar los contenidos", "seguí leyendo",
        "todos los derechos reservados", "newsletter", "compartir")


# check the site's robots.txt 
robots_files = {}

def allowed_by_robots(url):
    site = urlparse(url).scheme + "://" + urlparse(url).netloc
    if site not in robots_files:
        robots = RobotFileParser()
        try:
            response = requests.get(site + "/robots.txt", headers={"User-Agent": USER_AGENT}, timeout=15)
            robots.parse(response.text.splitlines() if response.status_code == 200 else [])
        except requests.RequestException:
            robots.parse([])   
        robots_files[site] = robots
    return robots_files[site].can_fetch("*", url)


# download the page with requests
def get_html(url):
    response = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=20)
    # fix the encoding so Spanish accents come out right
    if response.encoding is None or response.encoding.lower() == "iso-8859-1":
        response.encoding = response.apparent_encoding
    return response.text

def get_html_with_browser(url):
    page.goto(url, wait_until="domcontentloaded", timeout=45000)
    page.wait_for_timeout(3000)   # give the article 3 seconds to load
    return page.content()


def get_article_info(soup):
    for script in soup.find_all("script", type="application/ld+json"):
        try:
            data = json.loads(script.get_text())
        except json.JSONDecodeError:
            continue
        if isinstance(data, dict) and "@graph" in data:
            data = data["@graph"]
        if isinstance(data, dict):
            data = [data]
        for item in data:
            if isinstance(item, dict) and "datePublished" in item:
                return item
    return {}


def get_meta(soup, attribute, value):
    tag = soup.find("meta", attrs={attribute: value})
    if tag and tag.get("content"):
        return tag["content"].strip()
    return ""


def get_title(soup):
    title = get_meta(soup, "property", "og:title")
    if title == "" and soup.find("h1"):
        title = soup.find("h1").get_text(" ", strip=True)
    return title


def get_author(soup, info):
    authors = info.get("author", [])
    if not isinstance(authors, list):
        authors = [authors]

    names = []
    for author in authors:
        if isinstance(author, dict):
            author = author.get("name", "")
        if isinstance(author, str) and author.strip() != "":
            names.append(author.strip())

    if names == []:
        meta_author = get_meta(soup, "name", "author")
        if meta_author != "" and not meta_author.startswith("http"):
            names.append(meta_author)

    # remove "Por " / "By " in front of names
    names = [name.removeprefix("Por ").removeprefix("By ") for name in names]
    return "; ".join(names)


def get_date(soup, info):
    date = info.get("datePublished", "")
    if not isinstance(date, str) or date == "":
        date = get_meta(soup, "property", "article:published_time")
    return date[:10]   # keep just YYYY-MM-DD


def get_paragraphs(part_of_page):
    paragraphs = []
    for p in part_of_page.find_all("p"):
        text = " ".join(p.get_text(" ", strip=True).split())
        if len(text) < 30:                     # menu items, captions
            continue
        if text.lower().startswith(JUNK):
            continue
        if paragraphs and paragraphs[-1] == text:   # same paragraph twice in a row
            continue
        paragraphs.append(text)
    return paragraphs


def get_text(soup):
    for tag in soup.find_all(["script", "style", "noscript", "nav", "footer", "aside", "form"]):
        tag.decompose()

    # look inside the <article> tag first. if nothing is there, search the whole page
    paragraphs = []
    article = soup.find("article")
    if article is not None:
        paragraphs = get_paragraphs(article)
    if paragraphs == []:
        paragraphs = get_paragraphs(soup)
    return "\n\n".join(paragraphs)


def parse_page(html):
    soup = BeautifulSoup(html, "html.parser")
    info = get_article_info(soup)
    return {"title": get_title(soup),
            "author": get_author(soup, info),
            "date": get_date(soup, info),
            "text": get_text(soup)}   


def scrape(url):
    # Pagina12 only works in a browser. everything else tries requests first
    if "pagina12.com.ar" in url:
        return parse_page(get_html_with_browser(url))

    article = parse_page(get_html(url))
    if len(article["text"]) < MIN_CHARS:
        try:
            browser_article = parse_page(get_html_with_browser(url))
            if len(browser_article["text"]) > len(article["text"]):
                article = browser_article
        except Exception as error:
            # keep what requests found instead of losing the whole article
            print("    browser failed:", error)
    return article



with open(INPUT_FILE, newline="", encoding="utf-8-sig") as f:
    urls = list(csv.DictReader(f))

columns = ["source_name", "url", "title", "author", "date", "text", "char_count", "status"]

# open the browser once
playwright = sync_playwright().start()
browser = playwright.chromium.launch()
page = browser.new_page(user_agent=USER_AGENT)

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=columns)
    writer.writeheader()

    for i, row in enumerate(urls, start=1):
        url = row["URL"].strip()
        print(f"[{i}/{len(urls)}] {url}")
        result = {"source_name": row["Source Name"], "url": url}

        if not allowed_by_robots(url):
            result["status"] = "blocked_by_robots"
        else:
            try:
                article = scrape(url)
                result.update(article)
                result["char_count"] = len(article["text"])
                if len(article["text"]) >= MIN_CHARS:
                    result["status"] = "ok"
                else:
                    result["status"] = "check_manually"
            except Exception as error:
                print("    failed:", error)
                result["status"] = "failed"

        print("    " + result["status"])
        writer.writerow(result)
        f.flush()  
        time.sleep(DELAY)

browser.close()
playwright.stop()
print(f"Done. Check rows in {OUTPUT_FILE} where status is not 'ok'.")
