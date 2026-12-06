imiona=["Zofia","Maja","Nikodem","Antoni"]
print("Posortowane imiona w kolejności alfabetycznej:", sorted(imiona))
imiona.append("Hanna")
imiona.append("Leon")
print("Imię ostatniej osoby na liście: ",imiona.pop(-1))
imiona.insert(3, "Oliwia")
imiona.reverse()
imiona=imiona*2