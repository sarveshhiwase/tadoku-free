import concurrent.futures
import os
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

# Configuration
BASE_URL = "https://tadoku.org/japanese/en/free-books-en/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
}
MAX_THREADS = 5

def download_pdf(pdf_url, folder_path):
    """Downloads the PDF from the URL into the specified folder."""
    # Grab the last part of the URL to ensure a unique name if title fails
    safe_title = pdf_url.split('/')[-1].replace('.pdf', '')

    file_path = os.path.join(folder_path, f"{safe_title}.pdf")

    # Skip if already downloaded
    if os.path.exists(file_path):
        print(f"[SKIP] Already exists: {file_path}")
        return

    print(f"[*] Downloading: '{safe_title}'...")
    try:
        response = requests.get(pdf_url, headers=HEADERS, stream=True, timeout=15)
        if response.status_code == 200:
            with open(file_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=1024):
                    if chunk:
                        f.write(chunk)
            print(f"[+] Saved: {file_path}")
        else:
            print(f"[-] Failed to download '{safe_title}'. Status: {response.status_code}")
    except Exception as e:
        print(f"[-] Error downloading {pdf_url}: {e}")

def process_book_page(page_url):
    """Scrapes a single book page and triggers the PDF download."""
    try:
        page_resp = requests.get(page_url, headers=HEADERS, timeout=10)
        page_soup = BeautifulSoup(page_resp.content, 'html.parser')

        # 2. Get the category/level
        level_text = "Unknown_Level"
        tags = page_soup.find_all(lambda tag: tag.name == 'a' and 'Level' in tag.text)
        for t in tags:
            if 'Level' in t.text:
                level_text = t.text.strip()
                break

        if "Start" in level_text:
            level_text = "Level S"

        # 3. Create folder safely
        os.makedirs(level_text, exist_ok=True)

        # 4. Find the PDF div and download link
        pdf_div = page_soup.find('div', class_='bd-lookinside-pdf')
        pdf_div = page_soup.find('div', class_='bd-lookinside-pdf')
        if pdf_div:
            # Get all 'a' tags with an href
            pdf_link_tags = pdf_div.find_all('a', href=True)

            # Always check the length first so your scraper doesn't crash
            # if a page happens to have only 1 link
            if len(pdf_link_tags) >= 2:
                # Grab the second link (index 1)
                pdf_link_tag = pdf_link_tags[1]
                pdf_url = pdf_link_tag['href']
                print(f"Got the second link: {pdf_url} now downloading  it")
                download_pdf(pdf_url, level_text)
            else:
                print("Not enough links found in this div.")
        else:
            pass # Skipping silently if no PDF is available for this specific book

    except Exception as e:
        print(f"[-] Error parsing page {page_url}: {e}")

def scrape_tadoku_books():
    print(f"Fetching main page: {BASE_URL}")
    response = requests.get(BASE_URL, headers=HEADERS)
    soup = BeautifulSoup(response.content, 'html.parser')

    book_links = soup.find_all('a', href=True)
    book_pages = set()

    for link in book_links:
        href = link['href']
        if "/book/" in href or "tadoku.org/japanese/book/" in href:
            book_pages.add(urljoin(BASE_URL, href))

    book_pages = list(book_pages)
    print(f"Found {len(book_pages)} unique book pages. Starting concurrent downloads...")

    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
        executor.map(process_book_page, book_pages)

    print("All tasks completed!")

if __name__ == "__main__":
    scrape_tadoku_books()
