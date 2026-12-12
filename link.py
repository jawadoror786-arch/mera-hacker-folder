import requests
print("=== Mr Jawad Link Checker ===")
print("By Swat Cyber King")
print("")
link = input("Link dalo: ")
if not link.startswith("http"):
    link = "https://" + link
print("\nChecking...")
try:
    r = requests.get(link, timeout=5)
    print("Status:", r.status_code)
    if r.status_code == 200:
        print("Result: Link Chal Raha Hai")
    else:
        print("Result: Link Mein Masla Hai")
except:
    print("Result: Link Kharab / Fake Ho Sakta Hai")
if "http://" in link:
    print("Warning: Ye Secure Nahi Hai!")
else:
    print("Secure Hai: https Laga Hai")
if "free" in link or "giveaway" in link or "win" in link:
    print("Danger: Free/Win Wala Lalach Hai, Bach Ke!")

