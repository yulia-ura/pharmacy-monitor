import requests

url = "https://planetazdorovo.ru/krasnogorsk/catalog/lekarstva-i-bad/protivovospalitelnye/dostineks-tab-0-5mg-32246/"

response = requests.get(url, timeout=30)

print("Status:", response.status_code)
print("Length:", len(response.text))
print(response.text[:500])
