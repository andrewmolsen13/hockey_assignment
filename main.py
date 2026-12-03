import pandas as pd
from bs4 import BeautifulSoup as bs
from urllib.parse import urljoin
import requests
from team_season import TeamSeason

#Pull the first page first
next_url = "https://www.scrapethissite.com/pages/forms/"

page_number = 1 

teams = []

while next_url:

    print(f"Scraping page {page_number}...")
    current_url = next_url
    #get the url
    response = requests.get(current_url, timeout=10)
    #stop if it timesout
    response.raise_for_status()

    #convert html to searchable object
    soup = bs(response.text, "html.parser")

    team_cards = soup.select("tr.team")

    for card in team_cards:

        #sang the team info
        team_name = card.select_one("td.name").get_text(strip = True)
        year = card.select_one("td.year").get_text(strip = True)
        wins = int(card.select_one("td.wins").get_text(strip = True))
        losses = int(card.select_one("td.losses").get_text(strip = True))
        
        try:
            ot_losses = int(card.select_one("td.ot-losses").get_text(strip = True))
        except ValueError:
            ot_losses = 0
        
        win_pct = float(card.select_one("td.pct.text-success, td.pct.text-danger").get_text(strip = True))
        goals_for = int(card.select_one("td.gf").get_text(strip = True))
        goals_agnst = int(card.select_one("td.ga").get_text(strip = True))

        teams.append(TeamSeason(
            team_name, year, wins, 
            losses, ot_losses, win_pct, 
            goals_for, goals_agnst
        ))
        
    next_link = soup.select_one(f"li a[aria-label='Next']")

    if next_link: 
        next_url = urljoin(current_url, next_link["href"])
        page_number += 1
    else:
        next_url = None

team_data = []
for team in teams:
    team_data.append(team.to_dict())

team_df = pd.DataFrame(team_data)

team_df.to_csv("team_seasons.csv", index = False)

