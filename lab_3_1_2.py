liczba = 2
ile = 0

while ile < 10:
    dzielnik = 2

    while True:
        if liczba % dzielnik == 0:
            break
        dzielnik += 1

    if liczba == dzielnik:
        ile += 1
        print(liczba, end=", " if ile < 10 else "\n")

    liczba += 1