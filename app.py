import requests
from bs4 import BeautifulSoup

import database

web = requests.get("https://ccms.pitc.com.pk/")

# print(web)

soup = BeautifulSoup(web.text,"html.parser")
# print(soup.prettify())


for i in soup.find_all("img"):
    image = i.get("src")
    print(image)
    database.table(link=None, image=image)

for i in soup.find_all("a"):
    link = i.get("href")
    print(link)
    database.table(link=link, image=None)




