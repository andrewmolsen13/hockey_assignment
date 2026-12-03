import pandas as pd
from bs4 import BeautifulSoup as bs
from urllib.parse import urljoin
import requests
from team_season import TeamSeason

#Pull the first page first
next_url = "https://www.scrapethissite.com/pages/forms/?page_num=1"

page_number = 1 

current_url = next_url
#get the url
response = requests.get(current_url, timeout=10)
#stop if it timesout
response.raise_for_status()

#convert html to searchable object
soup = bs(response.text, "html.parser")

team_cards = soup.select("tr.team")

for card in team_cards:
    team_name = card.select_one("td.name").get_text(strip = True)
    print(team_name)