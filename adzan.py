import requests

target_url = "https://api.aladhan.com/v1/timingsByCity/09-12-2025?city=Jakarta&country=Indonesia&method=20"

print(f"Target url; {target_url}")
#HTTP GET (tarik data)
response = requests.get(target_url)
# konvensi ke json 
data_json = response.json()
print("respon data:", data_json)
shubuh = data_json['data'] ['timings'] ['Fajr']
print(f"sholat shubuh: {shubuh}")