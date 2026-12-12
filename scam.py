print("=== PAKISTAN SCAM DETECTOR ===")
print("By Swat Cyber King - Duniya Ka Pehla Urdu Scam Tool")
print("")

msg = input("Wo Message Yahan Paste Karo: ")
msg = msg.lower()

scams = ["bisp", "13500", "ehsaas", "benazir", "free atta", "lottery", "jeet gaye", "package ruk", "sim band", "account band", "inami", "click karo", "otp", "pin code bhejo", "easypaisa", "jazzcash"]

found = []
for word in scams:
    if word in msg:
        found.append(word)

print("\n--- RESULT ---")
if len(found) >= 2:
    print("🚨 KHATRA! YE 100% SCAM HAI!")
    print("Isme Ye Scam Wale Alfaz Mile:", found)
    print("Is Message Ko DELETE Kar Do, Kisi Ko OTP Mat Dena!")
elif len(found) == 1:
    print("⚠️ SHAK WALA MESSAGE HAI!")
    print("Isme Ye Mila:", found)
    print("Bach Ke Raho, Link Par Click Mat Karo!")
else:
    print("✅ SAFE LAG RAHA HAI")
    print("Isme Koi Scam Wala Lafz Nahi Mila")

