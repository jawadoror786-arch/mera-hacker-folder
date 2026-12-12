import random
print("=== Mr Jawad GAME ===")
print("Maine 1 se 10 Tak Number Socha Hai!")
print("")

secret = random.randint(1, 10)
chance = 3

for i in range(chance):
    guess = int(input("Tumhara Andaza Kya Hai? "))
    if guess == secret:
        print("🎉 JEET GAYE! Tum To Genius Ho!")
        break
    elif guess < secret:
        print("Thora Upar Jao! 👆")
    else:
        print("Thora Neeche Aao! 👇")
else:
    print("Haar Gaye! Number Tha:", secret)

print("Phir Khelo? Dobara Chalao!")
