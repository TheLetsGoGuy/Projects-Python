import requests
# function craeted to get everything from the url and write it to somewhare with given location by the user
def fetchAndSaveToFile(url, path):
    # url saved in r to use it
    r = requests.get(url)
    # open the path and write (w)  with encoding utf-8 to support all the characters in the website
    with open(path, "w", encoding="utf-8") as f:
        # saving the scrap into a text file to be used later
        f.write(r.text)
# url input
url = "https://timesofindia.indiatimes.com/topic/operation-sindoor/news"
# running the function with a path
fetchAndSaveToFile(url, "data/times.html")