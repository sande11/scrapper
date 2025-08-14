from bs4 import BeautifulSoup
import requests

url = "https://www.scrapperthissite.com/pages/forms/"

page = requests.get(url)

BeautifulSoup(page.text, 'html')