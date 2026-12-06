lista={
    "skyr naturalny":3.70,
    "Żelki kwaśne":5.20,
    "Płatki owsiane":7.30,
    "Ananas":7.99,
    "kakao":13.10
}
print("Lista zakupów: ")
for produkt, cena in lista.items():
    print(f"\t{produkt}: {cena:.2f} zł")

wydatek=sum(lista.values())
print (f"Zakupy będą kosztowały: {wydatek} zł")