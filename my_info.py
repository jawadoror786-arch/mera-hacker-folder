import requests

print("Checking Your Info...")
data = requests.get("http://ip-api.com/json/").json()
print("Your IP:", data.get("query"))
print("Country:", data.get("country"))
print("City:", data.get("city"))
print("ISP:", data.get("isp"))
print("Made By Mr Jawad")
