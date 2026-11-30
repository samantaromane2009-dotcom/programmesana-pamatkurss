#Samanta,30.12.26. Izklaidēt cilvēku.

vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))

# Formula parāda kā tiek aprēķināti dueļa punkti, lai cilvēks pēc programmas izpildījuma varētu pārliecinātis, ka programma nav kļūdijusies aprēķinos.
rezultats = (speks ** 2) * veiksme

print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")