goscie=int(input("Podaj ilość gości w restauracji: "))
n=int(input("Podaj ilość dań zostało zamówionych w restauracji: "))

suma=0
licznik=0

while licznik<n:
    suma+=float(input(f"Podaj cenę dania {licznik +1}:"))
    licznik+=1

print(f"Każdy z gości płaci: {suma/goscie:.2f}")