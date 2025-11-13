print("ESERCIZIO QDV")
print("--------------------------------------------")

import csv
from operator import itemgetter

file_indicatore = open("indicatore.txt", "r", encoding="utf-8")
file_qdv = open("20201214_QDV2020_001.csv", "r", encoding="utf-8")

qdv = csv.DictReader(file_qdv) # lista di dizionari

dizionario = {}

for riga_i in file_indicatore:
    for r in qdv:
        if riga_i.strip() == r["INDICATORE"]:
            dizionario[r["NOME PROVINCIA (ISTAT)"]] = float(r["VALORE"])

lista_Tuple = sorted(dizionario.items(), key=itemgetter(1), reverse=True)

for i in lista_Tuple:
    print(i[0].ljust(30), ":",str(i[1]))



file_indicatore.close()
file_qdv.close()



