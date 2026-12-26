import csv
import random
from statistics import mean

import networkx as nx

from izgradi_graf import izgradi_graf
from pregled_podataka import putanja_izlaza, ucitaj_luke


def generiraj_slucajnu_mrezu(graf, sjeme):
    n = graf.number_of_nodes()
    m = graf.number_of_edges()

    return nx.gnm_random_graph(n, m, seed=sjeme)

def procijeni_udaljenost(graf, sjeme):
    vrhovi = max(nx.connected_components(graf), key=len)
    komponenta = graf.subgraph(vrhovi).copy()

    uzorak = random.Random(sjeme).sample(list(komponenta), 100)
    zbroj_udaljenosti = 0

    for polaziste in uzorak:
        udaljenosti = nx.single_source_shortest_path_length(komponenta, polaziste)
        zbroj_udaljenosti += sum(udaljenosti.values())

    broj_udaljenosti = len(uzorak) * (komponenta.number_of_nodes() - 1)
    return zbroj_udaljenosti / broj_udaljenosti

def main():
    luke, _ = ucitaj_luke()
    stvarni_graf = izgradi_graf(luke)

    udaljenosti = []
    grupiranja = []

    for i in range(100):
        slucajni_graf = generiraj_slucajnu_mrezu(stvarni_graf, sjeme=42 + 2 * i)

        udaljenosti.append(procijeni_udaljenost(slucajni_graf, sjeme=123 + 2 * i))
        grupiranja.append(nx.average_clustering(slucajni_graf))

        if (i + 1) % 10 == 0:
            print(f"Gotovo {i + 1}/100 mreža")

    putanja = putanja_izlaza("rezultati_slucajnih_mreza.csv")
    with putanja.open("w", newline="", encoding="utf-8") as datoteka:
        pisac = csv.writer(datoteka)
        pisac.writerow(["udaljenost", "grupiranje"])
        pisac.writerows(zip(udaljenosti, grupiranja))

    print("\nProsječna udaljenost:")
    print(f"Minimum: {min(udaljenosti):.6f}")
    print(f"Prosjek: {mean(udaljenosti):.6f}")
    print(f"Maksimum: {max(udaljenosti):.6f}")

    print("\nKoeficijent grupiranja:")
    print(f"Minimum: {min(grupiranja):.6f}")
    print(f"Prosjek: {mean(grupiranja):.6f}")
    print(f"Maksimum: {max(grupiranja):.6f}")


if __name__ == "__main__":
    main()
