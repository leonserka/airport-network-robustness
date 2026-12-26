import csv
import networkx as nx
from pregled_podataka import PODACI, putanja_izlaza, ucitaj_luke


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


def ucitaj_graf():
    luke, _ = ucitaj_luke()
    return izgradi_graf(luke)


def segmenti_bridova(graf, polozaji):
    segmenti = []

    for polaziste, odrediste in graf.edges():
        (x1, y1), (x2, y2) = sorted((polozaji[polaziste], polozaji[odrediste]))
        if x2 - x1 <= 180:
            segmenti.append([(x1, y1), (x2, y2)])
            continue

        pomaknuti_x2 = x2 - 360
        if pomaknuti_x2 == x1:
            segmenti.append([(x1, y1), (x1, y2)])
            continue

        udio = (-180 - x1) / (pomaknuti_x2 - x1)
        sirina_na_granici = y1 + udio * (y2 - y1)
        segmenti.append([(x1, y1), (-180, sirina_na_granici)])
        segmenti.append([(180, sirina_na_granici), (x2, y2)])

    return segmenti


def nacrtaj_mrezu(graf):
    import matplotlib.pyplot as plt
    from matplotlib.collections import LineCollection
    from matplotlib.lines import Line2D

    with (PODACI / "airports.dat").open(encoding="utf-8", newline="") as datoteka:
        polozaji = {
            red[0]: (float(red[7]), float(red[6]))
            for red in csv.reader(datoteka)
            if red[0] in graf
        }

    slika, os = plt.subplots(figsize=(11, 4.5))
    slika.subplots_adjust(left=0.07, right=0.99, top=0.97, bottom=0.16)
    os.set_facecolor("#f7f9fb")
    os.set_axisbelow(True)
    os.grid(color="#c7d1dc", linewidth=0.5)

    bridovi = LineCollection(
        segmenti_bridova(graf, polozaji), colors="#275a82", linewidths=0.4, alpha=0.09
    )
    os.add_collection(bridovi)
    duzine, sirine = zip(*polozaji.values())
    vrhovi = os.scatter(duzine, sirine, s=4, c="#14344b", alpha=0.72, linewidths=0)
    os.set_xlim(-180, 180)
    os.set_ylim(-65, 85)
    os.set_xticks([-120, -60, 0, 60, 120], ["120° Z", "60° Z", "0°", "60° I", "120° I"])
    os.set_yticks([-60, -30, 0, 30, 60], ["60° J", "30° J", "0°", "30° S", "60° S"])

    oznaka_brida = Line2D([0], [0], color="#557cb0", linewidth=1)
    os.legend(
        [oznaka_brida, vrhovi], ["Izravna veza", "Zračna luka"],
        loc="upper center", bbox_to_anchor=(0.5, -0.07), ncol=2, frameon=False,
    )
    slika.savefig(putanja_izlaza("mreza_zracnih_luka.png"), dpi=300)
    plt.close(slika)


def main():
    graf = ucitaj_graf()
    print("Vrhovi:", graf.number_of_nodes())
    print("Bridovi:", graf.number_of_edges())
    nacrtaj_mrezu(graf)


if __name__ == "__main__":
    main()
