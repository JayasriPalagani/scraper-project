import requests
from bs4 import BeautifulSoup

def scrape_website(url, tag, class_name):
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    # Handle optional class
    if class_name:
        elements = soup.find_all(tag, class_=class_name)
    else:
        elements = soup.find_all(tag)

    # Extract text
    data = [el.text.strip() for el in elements if el.text.strip()]

    return data