# imported requests and beautifulsoup
import requests
from bs4 import BeautifulSoup

# we open sample html save to be usable as html_doc
with open("sample.html", "r") as f:
    html_doc=f.read()
# we turn the readable html doc to as a special object soup file that is convenient for the the beautifulsoup to use
soup = BeautifulSoup(html_doc, 'html.parser')
# to prettify the soup
#print(soup.prettify())
# to print title
#print(soup.title)
# to find all the div tags
#print(soup.find_all("div"))
# to find the specific indexed div
#print(soup.find_all("div")[1]) # here it the 1th index
# to find the type of the tags
#print(type(soup.find_all("div"))) # we can use the indexing here also
# to find and print all the anchor tag <a>
#for link in soup.find_all("a"):
    # print the href inbuded link inside anchor
    #print(link.get("href"))
    # to fetch only text 
    #print(link.get_text())
# an object for local file links with specific id
#s= soup.find(id="link3")
# print(s)
# s.get is used to fetch the url or link from the s
#print(s.get("href"))
# get_text works with any tag  
#print(soup.span.get_text())
# here only italic class is selected
#print(soup.select("div.italic"))
# italic id is selected
#print(soup.select("span#italic"))
#print(soup.span.get("class"))
# to access the 
for child in soup.find(class_="container").children:
    print(child)