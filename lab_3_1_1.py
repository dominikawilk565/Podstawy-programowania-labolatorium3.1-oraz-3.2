paliwo=100
paliwo_zuzyte_za_s=10
czas=0
while paliwo>10:
    czas+=1
    paliwo-=paliwo_zuzyte_za_s
    print(f"zostalo {paliwo}l paliwa")


print("Koniec lotu")