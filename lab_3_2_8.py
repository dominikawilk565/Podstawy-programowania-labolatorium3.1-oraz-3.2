from xml.dom.minidom import ProcessingInstruction

stopnie = (
 "Szeregowy",
 "Kapral",
 "Sierżancie",
 "Porucznik",
 "Kapitan",
 "Major",
 "Pułkownik",
)
ilosc_stopnii=len(stopnie)
Major_index=stopnie.index("Major")
Pułkownik_wstepowanie="Pułkownik" in stopnie

print(f"Ilość stopni: {ilosc_stopnii}")
print(f"Index majora: {Major_index}")
print(f"Czy występuje stopień Pułkownik: {Pułkownik_wstepowanie}")