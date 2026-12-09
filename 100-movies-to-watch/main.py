# +----------------------------------------------------------------------------+
# | CARDUI TECH v1.0.0
# +----------------------------------------------------------------------------+
# | Copyright (c) 2026 - 2026, CARDUITECH.COM (www.carduitech.com)
# | Vanessa Reteguín <vanessa@reteguin.com>
# | Released under the MIT license
# | www.carduitech.com/license/
# +----------------------------------------------------------------------------+
# | Author.......: Vanessa Reteguín <vanessa@reteguin.com>
# | First release: November 4th, 2023
# | Last update..: November 11th, 2023
# | WhatIs.......: 100 Movies To Watch Web Scapper - Main
# +----------------------------------------------------------------------------+

# ------------------------ Tasks ------------------------
# [X] Scrape the top 100 movies of all time from empireonline.com
# [X] Generate a text file called movies.txt that lists all the movie titles in ascending order

# ------------------------- Libraries -------------------------
import requests
from bs4 import BeautifulSoup

# ------------------------- Constants -------------------------
URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"

# --------------------------- Code ----------------------------
response = requests.get(URL)
website_html = response.text

soup = BeautifulSoup(website_html, 'html.parser')

all_movies_titles = soup.find_all(name="h3", class_="title")

"""
for i in all_movies_titles:
    title_tag = str(i)
    title_str = (title_tag.split(">"))[1].split("<")[0]
    print(title_str)

    with open("best_100_movies.txt", mode="a") as txt_file:
        txt_file.write(f"\n{title_str}")
"""

#(Más corto)

movie_titles = [movie.getText() for movie in all_movies_titles]
#print(movie_titles[::-1])

for movie in movie_titles[::-1]:
    with open("best_100_movies.txt", mode="a") as txt_file:
        txt_file.write(f"{movie}\n")
    print(movie)
