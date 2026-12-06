n = int(input("Podaj liczbę studentów: "))
i=0
suma=0

while True:
    if i == n:
        break

    punkty=float(input(f"Podaj ilość punktów studenta {i+1}: "))
    if punkty<0 or punkty>100:
        print("Punkty muszą być z zakresu 0-100")
        continue
    i+=1
    suma+=punkty

if n>0:
    print(f"Średnia ilość punktów w grupie: {suma/n:.2f}")