# Tadoku Free Japanese Books Archive & Scraper

A fast, multithreaded Python web scraper designed to download all free Japanese graded readers from [Tadoku (NPO多言語多読)](https://tadoku.org/japanese/en/free-books-en/). This repository includes the scraping tools and a complete, organized archive of the books.

> **⚠️ COPYRIGHT DISCLAIMER:** This repository is for educational purposes, archiving, and personal language learning only. All rights, copyrights, and ownership of the books, PDFs, and artwork belong exclusively to [NPO Tadoku Supporters](https://tadoku.org/) and their respective authors. This project is not affiliated with NPO Tadoku. If you find these resources helpful, please support the creators by purchasing their official physical books, joining their club, or donating on their website!

---

## 📥 Direct Download
Don't want to run the code? You can download the entire sorted collection of books (446 MB) directly here:
**[👉 Download books.zip (Direct Raw Link)](https://github.com/sarveshhiwase/tadoku-free/raw/master/books.zip)**

---

## Features
* **Lightning Fast:** Uses Python's `ThreadPoolExecutor` for concurrent PDF downloading.
* **Smart Categorization:** Automatically creates and organizes books into difficulty-level folders (e.g., Level S, Level 0, Level 1).
* **Native Japanese Titles:** Safely strips illegal file characters while preserving the original Kanji and Kana filenames.
* **Duplicate Prevention:** Skips existing files and safely handles duplicate URLs on the host site.
* **Integrity Checking:** Includes a PowerShell utility to verify downloaded files using MD5 hashes.

## Repository Contents
* `scraper.py`: The multithreaded Python web scraper.
* `books.zip`: A compressed archive of all the books. Tracked using Git LFS.

## How to Use the Scraper

If you want to run the scraper yourself to get the latest updates from Tadoku, follow these steps:

1. **Install Dependencies:**
Ensure you have Python installed, then install the required libraries:
```bash
pip install requests beautifulsoup4
```
