import os, re, csv, time, hashlib, datetime, requests
from selenium import webdriver
from selenium.webdriver.common.by import By

DATA = os.path.expanduser("~/project/data")
NOW = datetime.datetime.now()
RUN = NOW.strftime("%Y%m%d_%H%M")
SCRAPED_AT = NOW.strftime("%Y-%m-%d %H:%M:%S")
HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) Chrome/120 Safari/537.36"}

# One entry per website. "pages" = (category, url). Only change selectors here.
SITES = [
    {"name": "webscraper", "home": "https://webscraper.io", "currency": "USD",
     "pages": [("Laptops", "https://webscraper.io/test-sites/e-commerce/scroll/computers/laptops"),
               ("Tablets", "https://webscraper.io/test-sites/e-commerce/scroll/computers/tablets"),
               ("Phones",  "https://webscraper.io/test-sites/e-commerce/scroll/phones/touch")],
     "card": ".thumbnail", "title": ".title", "price": ".price",
     "description": ".description", "reviews": ".review-count", "image": "img"},

    {"name": "scrapingcourse", "home": "https://www.scrapingcourse.com", "currency": "USD",
     "pages": [("Clothing", "https://www.scrapingcourse.com/infinite-scrolling")],
     "card": ".product-item", "title": ".product-name", "price": ".product-price",
     "description": None, "reviews": None, "image": "img"},

    {"name": "oxylabs", "home": "https://sandbox.oxylabs.io", "currency": "EUR",
     "pages": [("Games", f"https://sandbox.oxylabs.io/products?page={n}") for n in range(1, 31)],
     "card": ".product-card", "title": "h4.title", "price": ".price-wrapper",
     "description": None, "reviews": None, "image": "img",
     "category": ".category",        # genre is read from each product
     "scroll": False},               # normal pages, no infinite scroll
]

SAVED_IMAGES = {}                    # image url -> HDFS path, so each image is downloaded once

def start_browser():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1400,1000")
    return webdriver.Chrome(options=options)

def load_all_products(driver, site):
    """Scroll down (and click 'load more') until 3 tries in a row bring no new products."""
    last_count, tries = 0, 0
    for _ in range(200):                      # safety limit
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        if site.get("load_more"):
            buttons = driver.find_elements(By.CSS_SELECTOR, site["load_more"])
            if buttons and buttons[0].is_displayed():
                driver.execute_script("arguments[0].click();", buttons[0])
                time.sleep(2)
        count = len(driver.find_elements(By.CSS_SELECTOR, site["card"]))
        if count > last_count:
            last_count, tries = count, 0
        else:
            tries += 1
            if tries == 3:
                break

def parse_price(text):
    """'$1,149.99' -> '1149.99', '1.234,50 EUR' -> '1234.50', 'from 9,99' -> '9.99'"""
    match = re.search(r"\d[\d.,]*", text or "")
    if not match:
        return ""
    number = match.group().rstrip(".,")
    if "," in number and "." in number:
        if number.rfind(",") > number.rfind("."):          # European: 1.234,50
            number = number.replace(".", "").replace(",", ".")
        else:                                               # US: 1,234.50
            number = number.replace(",", "")
    elif "," in number:                                     # 9,99 or 1,299
        decimals = number.split(",")[-1]
        number = number.replace(",", ".") if len(decimals) == 2 else number.replace(",", "")
    elif "." in number and len(number.split(".")[-1]) == 3:  # European thousands: 2.499
        number = number.replace(".", "")
    return number

def get_text(card, selector):
    if not selector:
        return ""
    found = card.find_elements(By.CSS_SELECTOR, selector)
    return found[0].text.strip() if found else ""

def save_image(site_name, url):
    if not url or url.startswith("data:"):
        return ""
    if url in SAVED_IMAGES:
        return SAVED_IMAGES[url]
    try:
        response = requests.get(url, headers=HEADERS, timeout=20)
        response.raise_for_status()
    except requests.RequestException:
        return ""
    content = response.content
    folder = os.path.join(DATA, "images", site_name)
    os.makedirs(folder, exist_ok=True)
    ext = url.split("?")[0].rsplit(".", 1)[-1].lower()
    if ext not in ("jpg", "jpeg", "png", "webp", "gif", "svg"):
        ext = "jpg"
    name = hashlib.md5(url.encode()).hexdigest() + "." + ext
    with open(os.path.join(folder, name), "wb") as f:
        f.write(content)
    SAVED_IMAGES[url] = f"/project/images/{site_name}/{name}"   # path it will have in HDFS
    return SAVED_IMAGES[url]

def crawl_site(driver, site):
    rows, seen = [], set()
    for category, url in site["pages"]:
        driver.get(url)
        time.sleep(3)
        if site.get("scroll", True):
            load_all_products(driver, site)
        for card in driver.find_elements(By.CSS_SELECTOR, site["card"]):
            title_el = card.find_elements(By.CSS_SELECTOR, site["title"])
            # some shops cut long names with "..." and keep the full name in title=""
            title = (title_el[0].get_attribute("title") or title_el[0].text).strip() if title_el else ""
            links = card.find_elements(By.CSS_SELECTOR, "a")
            product_url = links[0].get_attribute("href") if links else url
            images = card.find_elements(By.CSS_SELECTOR, site["image"])
            image_url = images[0].get_attribute("src") if images else ""
            if not title or product_url in seen:
                continue
            seen.add(product_url)
            rows.append({
                "website": site["name"], "website_url": site["home"], "currency": site["currency"],
                "category": get_text(card, site.get("category")) or category,
                "name": title,
                "price": parse_price(get_text(card, site["price"])),
                "description": get_text(card, site["description"]),
                "reviews": get_text(card, site["reviews"]).split(" ")[0],
                "product_url": product_url, "image_url": image_url,
                "hdfs_image": save_image(site["name"], image_url),
                "scraped_at": SCRAPED_AT,
            })
        print(f"{site['name']} / {category}: {len(rows)} products so far")
    return rows

def save_csv(site_name, rows):
    folder = os.path.join(DATA, "raw")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, f"{site_name}_{RUN}.csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print("saved", path)

if __name__ == "__main__":
    driver = start_browser()
    try:
        for site in SITES:
            try:
                rows = crawl_site(driver, site)
            except Exception as error:                  # one broken site must not stop the others
                print(f"ERROR on {site['name']}: {error}")
                continue
            if rows:
                save_csv(site["name"], rows)
            else:
                print(f"WARNING: 0 products from {site['name']}, check its selectors (5.3)")
    finally:
        driver.quit()
