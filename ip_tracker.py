import requests
ip = input("Enter IP Address: ")
url = f"http://ip-api.com/json/{ip}"
data = requests.get(url).json()
print("Country:", data.get("country"))
print("City:", data.get("city"))
print("ISP:", data.get("isp"))
print("Made By Mr Jawad")
