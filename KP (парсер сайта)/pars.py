import requests

url = "https://catalog.onliner.by/sdapi/catalog.api/search/dram"
headers = {"User-Agent": "Mozilla/5.0"}
ram_list = []
page = 1

while True:
    params = {"group": 0, "group_limit": 0, "limit": 30, "page": page}
    data = requests.get(url, params=params, headers=headers).json()

    for p in data["products"]:
        price_info = (p.get("prices") or {}).get("price_min")
        desc = p.get("description_list") or []
        if not price_info or not desc or "ГБ" not in desc[0]:
            continue

        gb = float(desc[0].split()[0])
        price = float(price_info["amount"])
        ram_list.append((price / gb, price, int(gb), p["full_name"], p["html_url"]))

    print(f"Страница {page}/{data['page']['last']}")
    if page >= data["page"]["last"]:
        break
    page += 1

ram_list.sort()

print("\nТОП-15 САМОЙ ДЕШЁВОЙ ОПЕРАТИВКИ ЗА 1 ГБ:")
for per_gb, price, gb, name, link in ram_list[:15]:
    print(f"{per_gb:.2f} BYN/ГБ | {price} BYN ({gb} ГБ) — {name}\n{link}")
