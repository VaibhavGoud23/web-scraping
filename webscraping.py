import requests
import pandas
from bs4 import BeautifulSoup
response = requests.get("https://www.flipkart.com/search?q=realme8pro+4g&sid=tyy%2C4io&as=on&as-show=on&otracker=AS_QueryStore_OrganicAutoSuggest_1_4_na_na_na&otracker1=AS_QueryStore_OrganicAutoSuggest_1_4_na_na_na&as-pos=1&as-type=RECENT&suggestionId=iqoo+15+5g%7CMobiles&requestId=167abcea-4ea1-4f49-8c39-1d5643c71c0a&as-searchtext=iqoo")
#print(response)
soup = BeautifulSoup(response.content,"html.parser")
#print(soup)
names = soup.find_all("div",class_="RG5Slk")
name = []
for i in names[0:20]:
    d = i.get_text()
    name.append(d)
#print(name)

features = soup.find_all("div",class_="CMXw7N")
feature = []
for i in features[0:20]:
    d = i.get_text()
    feature.append(d)
#print(feature)

ratings = soup.find_all("span",class_="PvbNMB")
rating = []
for i in ratings[0:20]:
    d = i.get_text()
    rating.append(d)
#print(rating)

prices = soup.find_all("div",class_="hZ3P6w DeU9vF")
price =[]
for i in prices[0:20]:
    d = i.get_text()
    price.append(d)
#print(price)
links = soup.find_all("a",class_="k7wcnx")
link = []
for i in links[0:20]:
    d = "https://www.flipkart.com"+i["href"]
    link.append(d)
#print(link)

images = soup.find_all("img",class_="UCc1lI")
image = []
for i in images[0:20]:
    d = i["src"]
    image.append(d)
#print(image)

data = {"Names":name,
        "Price":price,
        "Feature":feature,
        "Ratings":rating,
        "Links":link,
        "Images":image,
        }
df = pandas.DataFrame(data)
#print(df)
df.to_csv("mob3_data.csv")