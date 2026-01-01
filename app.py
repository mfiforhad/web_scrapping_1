import csv
import requests
from bs4 import BeautifulSoup

startech = requests.get("https://www.startech.com.bd/monitor")

soup = BeautifulSoup(startech.content, "html.parser")

products = soup.find_all("div", class_="p-item-details")

data = []
with open("data.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = ["Name", "Resolution", "Display", "Port", "Features", "Price"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    for product in products:
        item_name = product.find("h4", class_="p-item-name").find("a").text
        feature = product.select(".short-description li")
        resolution = feature[0].get_text(strip=True)
        display = feature[1].get_text(strip=True)
        port = feature[2].get_text(strip=True)
        item_features = feature[3].get_text(strip=True)
        price_tag = product.find("span", class_="price-new")
        price = price_tag.get_text(
            strip=True) if price_tag else "Not available"
        # if price:
        #     in_stock_price = price.get_text(strip=True)
        # else:
        #     not_available = "Not available"

        item_details = {
            "Name": item_name,
            "Resolution": resolution,
            "Display": display,
            "Port": port,
            "Features": item_features,
            "Price": price
        }
        data.append(item_details)
        print(data)
    writer.writeheader()
    for i in data:
        writer.writerow(i)


# ['Samsung LS22D300GAW 21.5" 100Hz FHD IPS Monitor', 'Resolution: FHD (1920x1080)', 'Display: IPS, 100 Hz, 5ms GTG', 'Ports: VGA, HDMI', 'Features: Eye saver Mode, Flicker Free', '13,500à§³']
