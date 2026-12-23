import requests as rq
from bs4 import BeautifulSoup
import re


URL = "https://bycard.by/afisha/minsk/kino"
headers = {"User-Agent": "Mozilla/5.0"}
html = rq.get(URL, headers=headers, timeout=15).text
soup = BeautifulSoup(html, features="html.parser")

def get_text(card,tag,class_name,default = None):
    value = card.find(tag,class_= class_name,)
    return value.get_text(strip=True) if value else default

events = []
for card in soup.find_all("li","afisha__cell"):
    price_text = card.find("span", class_="event-card__price").get_text(strip=True)
    match = re.search(r"(\d+)", price_text.replace(" ", ""))
    price = int(match.group()) if match else None

    events.append({
        "name": get_text(card, "span", "event-card__name"),
        "age": get_text(card, "span", "event-card__age"),
        "dates": get_text(card,"span", "event-card__dates"),
        "price": price

    })


print(f"Найдено событий: {len(events)}")
priced_events = [e for e in events if e["price"] is not None]

lines = []
for i, e in enumerate(events, start=1):
    price_str = f"{e['price']} руб." if e["price"] is not None else "не указана"
    lines.append(f"{i}. {e['name']} | {e['age']} | {e['dates']} | {price_str}")

lines.append("")
if priced_events:
    prices = [e["price"] for e in priced_events]
    cheapest = min(priced_events, key=lambda e: e["price"])
    most_expensive = max(priced_events, key=lambda e: e["price"])
    avg_price = sum(prices) / len(prices)

    stats = [
        f"Мин. цена: {min(prices)}",
        f"Макс. цена: {max(prices)}",
        f"Средняя цена: {round(avg_price, 2)}",
        f"Самый дешёвый: {cheapest['name']} ({cheapest['price']})",
        f"Самый дорогой: {most_expensive['name']} ({most_expensive['price']})",
    ]
    lines.extend(stats)
    print("\n".join(stats))
else:
    lines.append("Цены не найдены.")
    print("Цены не найдены.")

with open("afisha_kino.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))


