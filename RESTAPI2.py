import requests

country_name = input("Введіть назву країни англійською: ")
url = f"https://restcountries.com/v3.1/name/{country_name}"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    if len(data) > 0:
        data = data[0]
        official_name = data['name']['official']
        capital = data['capital'][0] if 'capital' in data else "Немає"
        flag = data['flag']
        population = f"{data['population']:,}"
        latitude = data['latlng'][0]
        longitude = data['latlng'][1]

        print("\n* ІНФОРМАЦІЯ ПРО КРАЇНУ *")
        print(f"Офіційна назва: {official_name}")
        print(f"Столиця: {capital}")
        print(f"Прапор: {flag}")
        print(f"Населення: {population} осіб")
        print()
        print(f"Географічне положення: {official_name} розташована приблизно на широті {latitude} та довготі {longitude}.")
    else:
        print("Країна не знайдена. Перевірте правильність написання.")
else:
    print("Помилка запиту:", response.status_code)