import socket
import requests

site = input("Enter Website Name: ")
print("Checking...")

ip = socket.gethostbyname(site)
print("Website IP:", ip)

data = requests.get(f"http://ip-api.com/json/{ip}").json()
print("Country:", data.get("country"))
print("City:", data.get("city"))
print("ISP:", data.get("isp"))
print("Made By Mr Jawad")
