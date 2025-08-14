from bs4 import BeautifulSoup
import requests

url = "https://www.scrapperthissite.com/pages/forms/"

page = requests.get(url)

soup = BeautifulSoup(page.text, 'html.parser')

# print all form tags
for form in soup.find_all('form'):
    print(form)