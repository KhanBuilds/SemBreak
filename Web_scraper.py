# Importing required libraries for web scraping
import requests
from bs4 import BeautifulSoup 

# Getting webpage and parsing HTML
url= 'https://quotes.toscrape.com/'
response= requests.get(url)
soup= BeautifulSoup(response.text, 'html.parser')

# Extracting all available tags from the page
tags = soup.find_all('a', class_ ='tag')
# Displaying available tags and getting user choice
available_tags= [t.text for t in tags]
print(available_tags)
user_input= input("What tag do you want to choose: ")

# Validating user input
if user_input.strip().lower() not in available_tags:
    print("Invalid tag!!")
else:
    # Finding the matching tag and getting its URL
    for tag in tags:
        if tag.text.strip().lower()==user_input.strip().lower():
            user_url = url + tag['href']
            user_reponse= requests.get(user_url)
    
    # Parsing the tag-specific page and extracting quotes/authors
    usoup= BeautifulSoup(user_reponse.text, 'html.parser')
    authorsL= usoup.find_all('small', class_ = 'author')
    quo= usoup.find_all('span', class_="text")
    authors=[a.text for a in authorsL]
    quotes=[q.text for q in quo]
    
    # Displaying the results
    print(f"Fetching {user_input} quotes\n")
    print(f"Number of authors found: {len(authors)}")
    for quote, author in zip(quotes,authors):
            print(quote)
            print(f"        - {author}") 
            print("\n")




