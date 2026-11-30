import requests

url = "https://catalog.onliner.by/sdapi/catalog.api/search/dram?limit=30"

amounts = []

page_index = 1
max_page = 1

while page_index <= max_page:
	new_url = f"{url}&page={page_index}"
	response = requests.get(new_url)
	products = response.json()["products"]
	max_page = int(response.json()["page"]["limit"])
	for product in products:
		print(product["prices"]["price_min"]["amount"])
		amounts.append(float(product["prices"]["price_min"]["amount"]))
	print("---------------------------------------")
	page_index += 1

amounts.sort()

if len(amounts) > 0:
	print(amounts[0])