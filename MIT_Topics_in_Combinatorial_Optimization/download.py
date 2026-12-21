from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import os
import requests

START_URL: str = "https://math.mit.edu/~goemans/18438F09/"
DOWNLOAD_DIR: str = "."

os.makedirs(DOWNLOAD_DIR, exist_ok=True)

session = requests.Session()
session.headers.update({"User-Agent": "Mozilla/5.0"})


def download_pdf(url):
    try:
        response = session.get(url, timeout=30)
        response.raise_for_status()
        if not response.content.startswith(b"%PDF"):
            print(f"Skipping (not a PDF): {url}")
            return
        filename = os.path.basename(urlparse(url).path)
        if not filename:
            filename = "downloaded.pdf"
        filepath = os.path.join(DOWNLOAD_DIR, filename)
        base, ext = os.path.splitext(filename)
        counter = 1
        while os.path.exists(filepath):
            filepath = os.path.join(DOWNLOAD_DIR, f"{base}_{counter}{ext}")
            counter += 1
        with open(filepath, "wb") as file:
            file.write(response.content)
        print(f"Downloaded: {filepath}")
    except requests.RequestException as e:
        print(f"Error downloading {url}: {e}")


def find_pdfs(page_url):
    try:
        response = session.get(page_url, timeout=30)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        pdf_links = set()
        for link in soup.find_all("a", href=True):
            href = link["href"]
            if ".pdf" in href.lower():
                pdf_url = urljoin(page_url, href)
                pdf_links.add(pdf_url)
        return pdf_links
    except requests.RequestException as e:
        print(f"Error accessing {page_url}: {e}")
        return set()


print(f"Scanning: {START_URL}")
pdfs = find_pdfs(START_URL)
print(f"Found {len(pdfs)} PDF files.")
for pdf_url in pdfs:
    download_pdf(pdf_url)
print("Finished!")
