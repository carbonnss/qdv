from operator import itemgetter


def leggi_QDV(nome_file):
    lista_diz = []
    lista_indicatori = []
    with open(nome_file, 'r', encoding='utf-8') as f:
        f.readline()
        for line in f:
            campi = line.rstrip().split(',')

            diz = {'nome': campi[0],
                   'indicatore': campi[5],
                   'valore': float(campi[4])}
            lista_diz.append(diz)

    return lista_diz


def leggi_indicatore(nome_file, l_diz):
    lista_stampe = []
    lista_indicatori = []
    with open(nome_file, 'r', encoding='utf-8') as f:

        for line in f:
            lista_indicatori.append(line.rstrip())
            for diz in l_diz:
                if line.rstrip() == diz['indicatore']:
                    stampa = {'nome_prv': diz['nome'],
                              'valore': diz['valore']}
                    lista_stampe.append(stampa)

    print("Indicatori della qualità della vita:")
    for i in range(len(lista_indicatori)):
        print(f"{i + 1} {lista_indicatori[i]}\n")

    avvio = input("premere invio per leggere l'indicatore : ")

    if avvio == "":
        print("\nClassifica secondo l'indicatore 'Pos attivi': ")
        for diz in sorted(lista_stampe, key=itemgetter('valore'), reverse=True):
            print(f"> {diz['nome_prv']:<30} : {diz['valore']:>7.3f}")


def main():
    lista_diz = leggi_QDV('20201214_QDV2020_001.csv')
    leggi_indicatore('indicatore.txt', lista_diz)


main()
