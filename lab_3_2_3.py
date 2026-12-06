imie=input("Podaj imie: ")
print(f"Witaj {imie}")
wiek=input("Podaj wiek: ")
print(f"Twój wiek to:  {wiek}")
nazwisko=input("Podaj nazwisko: ")
print(f"Twoje inicjały to: {imie[0].upper()}.{nazwisko[0].upper()}")
tekst=str(input("Podaj łańcuch znaków: "))
for i in range(5):
    print(f"Wyświetlenie po raz {i+1}: {tekst}")
lancuch1=str(input("Podaj pierwszy łańcuch znaków: "))
lancuch2=str(input("Podaj drugi łańcuch znaków: "))
lancuch3=lancuch1 + " " + lancuch2
print(lancuch3)
pierwszy=str(input("Podaj drugi łańcuch znaków: "))
drugi=str(input("Podaj drugi łańcuch znaków: "))
trzeci= pierwszy[:len(pierwszy)//2] + drugi[:len(pierwszy)//2]
print(trzeci)