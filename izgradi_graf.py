import csv

import networkx as nx

from pregled_podataka import PODACI, ucitaj_luke


def izgradi_graf(luke):
    graf = nx.Graph()

    with (PODACI / "routes.dat").open(encoding="utf-8", newline="") as datoteka:
        for red in csv.reader(datoteka):
            polaziste = red[3]
            odrediste = red[5]
            if red[7] != "0":
                continue
            if polaziste not in luke or odrediste not in luke:
                continue
            if polaziste == odrediste:
                continue
            graf.add_edge(polaziste, odrediste)

    return graf


def main():
    luke, _ = ucitaj_luke()
    graf = izgradi_graf(luke)
    print("Vrhovi:", graf.number_of_nodes())
    print("Bridovi:", graf.number_of_edges())


if __name__ == "__main__":
    main()
