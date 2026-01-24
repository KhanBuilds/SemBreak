# Practice Scripts Collection

This repository contains various Python scripts I'm writing to practice different programming concepts and techniques.

## Scripts Overview

###  Path_Os.py
**File path and directory operations**
- Demonstrates the use of `pathlib` for modern path handling
- Shows how to get file information (name, suffix, existence check)
- Implements directory copying using `shutil.copytree()`
- Creates ZIP archives from folders using `shutil.make_archive()`
- Practical example of file system manipulation in Python

###  api_data_collector.py
**API data fetching and JSON handling**
- Makes HTTP GET requests to JSONPlaceholder API
- Handles API response validation (status code checking)
- Parses JSON data and extracts specific fields
- Saves API response data to a local JSON file with formatting
- Demonstrates basic REST API consumption patterns

###  filew.py
**File I/O operations and data manipulation**
- Interactive user input handling
- Appends user data to text files
- Demonstrates list operations (copy, append)
- Shows both file writing and reading operations
- Practices with file context managers (`with` statements)

###  Web_scraper.py
**Web scraping with BeautifulSoup**
- Scrapes quotes from quotes.toscrape.com
- Parses HTML using BeautifulSoup4
- Interactive tag selection from available options
- Extracts and displays quotes with their authors
- Handles user input validation and error cases
- Demonstrates CSS selector usage for web scraping

## Technologies Used
- **Requests** - HTTP library for API calls and web scraping
- **BeautifulSoup4** - HTML parsing for web scraping
- **Pathlib** - Modern path handling
- **Shutil** - High-level file operations
- **JSON** - Data serialization and deserialization

## Running the Scripts
Each script can be run independently:
```bash
python Path_Os.py
python api_data_collector.py
python filew.py
python Web_scraper.py
```

*Note: Make sure to install required dependencies: `pip install requests beautifulsoup4`*
