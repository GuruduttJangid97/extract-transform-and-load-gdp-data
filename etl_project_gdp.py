from bs4 import BeautifulSoup
import requests 
import pandas as pd
import numpy as np
from datetime import datetime

url = 'https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29'
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
} 

df = pd.DataFrame

r = requests.get(url, headers=HEADERS, timeout=15)
data = BeautifulSoup(r.text, "html.parser")
tables = data.find_all('tbody')
rows = tables[2].find_all('tr')

for row in rows:
	col = row.find_all('td')
	if len(col)!=0:
		if col[0].find('a') is not None and '—' not in col[2]:
			print(col[0].a.contents[0])
			print(col[2].contents[0])

