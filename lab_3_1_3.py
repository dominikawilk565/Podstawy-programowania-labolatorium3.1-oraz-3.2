Ulica=["Jagodowa", "Lipowa", "Kwiatowa", "Kasztanowa", "Polna"]

for ulica in Ulica:
    for blok in range(1,6):
        for lokal in range(1,11):
            print(f" ul.{ulica} {blok}/{lokal}")