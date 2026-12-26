import random
from time import perf_counter

import matplotlib.pyplot as plt
import networkx as nx

from izgradi_graf import ucitaj_graf
from pregled_podataka import putanja_izlaza
from vlastita_simulacija import simuliraj_obrnutim_redom


def velicina_najvece_komponente(graf):
    return max(
        (len(komponenta) for komponenta in nx.connected_components(graf)),
        default=0,
    )


def simuliraj_uklanjanje(graf, redoslijed):
    kopija = graf.copy()
    velicine = [velicina_najvece_komponente(kopija)]

    for vrh in redoslijed:
        kopija.remove_node(vrh)
        velicine.append(velicina_najvece_komponente(kopija))

    return velicine

def pronadi_prag(velicine):
    pocetna_velicina = velicine[0]

    for broj_uklonjenih, velicina in enumerate(velicine):
        if 2 * velicina <= pocetna_velicina:
            return broj_uklonjenih, velicina


def slucajni_redoslijed(graf, sjeme):
    redoslijed = list(graf.nodes())
    random.Random(sjeme).shuffle(redoslijed)
    return redoslijed


def nacrtaj_krivulje(krivulje):
    plt.figure(figsize=(8, 4.5))

    for naziv, velicine in krivulje.items():
        ukupno_luka = len(velicine) - 1
        pocetna_velicina = velicine[0]

        x = [100 * k / ukupno_luka for k in range(len(velicine))]
        y = [100 * velicina / pocetna_velicina for velicina in velicine]

        linija, = plt.step(x, y, where="post", label=naziv)
        k, _ = pronadi_prag(velicine)
        plt.scatter(x[k], y[k], color=linija.get_color(), zorder=3)

    plt.axhline(50, color="gray", linestyle="--", label="Prag od 50 %")
    plt.xlabel("Udio uklonjenih luka (%)")
    plt.ylabel("Relativna veličina najveće komponente (%)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(putanja_izlaza("krivulje_robusnosti.png"), dpi=300)
    plt.close()

def main():
    graf = ucitaj_graf()

    stupnjevi = dict(graf.degree())
    redoslijed_po_stupnju = sorted(
        graf.nodes(),
        key=lambda vrh: (-stupnjevi[vrh], vrh),
    )


    print("Računam međupoloženost...")

    medupolozenost = nx.betweenness_centrality(graf)
    redoslijed_po_medupolozenosti = sorted(
        graf.nodes(),
        key=lambda vrh: (-medupolozenost[vrh], vrh),
    )

    scenariji = [
        ("Slučajno", slucajni_redoslijed(graf, sjeme=42)),
        ("Prema početnom stupnju", redoslijed_po_stupnju),
        ("Prema početnoj međupoloženosti", redoslijed_po_medupolozenosti),
    ]

    susjedi = {
        vrh: list(popis)
        for vrh, popis in graf.adjacency()
    }

    krivulje = {}

    for naziv, redoslijed in scenariji:
        pocetak = perf_counter()
        velicine = simuliraj_uklanjanje(graf, redoslijed)
        vrijeme_networkx = perf_counter() - pocetak

        pocetak = perf_counter()
        vlastite_velicine = simuliraj_obrnutim_redom(susjedi, redoslijed)
        vrijeme_vlastito = perf_counter() - pocetak

        if vlastite_velicine != velicine:
            print(f"Rezultati se razlikuju u scenariju: {naziv}")
            return

        print(f"\n{naziv} — poklapa se svih {len(velicine)} vrijednosti")
        print(f"NetworkX: {vrijeme_networkx:.3f} s")
        print(f"Vlastiti algoritam: {vrijeme_vlastito:.3f} s")
        krivulje[naziv] = velicine
        broj_uklonjenih, velicina = pronadi_prag(velicine)
        udio = 100 * broj_uklonjenih / graf.number_of_nodes()

        print("Uklonjeno luka do praga:", broj_uklonjenih)
        print(f"Udio uklonjenih luka: {udio:.2f} %")
        print("Najveća komponenta na pragu:", velicina)
    nacrtaj_krivulje(krivulje)

if __name__ == "__main__":
    main()
