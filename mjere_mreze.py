from collections import Counter

import matplotlib.pyplot as plt
import networkx as nx

from izgradi_graf import izgradi_graf
from pregled_podataka import putanja_izlaza, ucitaj_luke


def osnovne_mjere(graf):
    gustoca = nx.density(graf)
    komponente = list(nx.connected_components(graf))
    broj_komponenti = len(komponente)
    najveca_komponenta = max(komponente, key=len)
    return gustoca, broj_komponenti, len(najveca_komponenta)

def ucitaj_stupnjeve(graf):
    stupnjevi = []
    for luka, stupanj in graf.degree():
        stupnjevi.append(stupanj)
    return stupnjevi

def nacrtaj_raspodjelu_stupnjeva(stupnjevi):
    raspodjela = Counter(stupnjevi)
    x = sorted(raspodjela)
    y = [raspodjela[stupanj] for stupanj in x]
    plt.figure(figsize=(8, 4))
    plt.bar(x, y, color="#36556d")
    plt.yscale("log")
    plt.xlabel("Stupanj zračne luke")
    plt.ylabel("Broj zračnih luka (logaritamska skala)")
    plt.tight_layout()
    plt.savefig(putanja_izlaza("raspodjela_stupnjeva.png"), dpi=300)
    plt.close()

def udaljenosti_najvece_komponente(graf):
    vrhovi = max(nx.connected_components(graf), key=len)
    najveca_komponenta = graf.subgraph(vrhovi).copy()
    prosjecna_udaljenost = nx.average_shortest_path_length(najveca_komponenta)
    dijametar = nx.diameter(najveca_komponenta, usebounds=True)

    return prosjecna_udaljenost, dijametar


def main():
    luke, _ = ucitaj_luke()
    graf = izgradi_graf(luke)
    gustoca, broj_komponenti, velicina_najvece = osnovne_mjere(graf)
    print(f"Gustoća: {gustoca:.6f}")
    print("Broj povezanih komponenti:", broj_komponenti)
    print("Veličina najveće komponente:", velicina_najvece)
    stupnjevi = ucitaj_stupnjeve(graf)
    prosjecni_stupanj = sum(stupnjevi) / len(stupnjevi)
    najveci_stupanj = max(stupnjevi)
    print(f"Prosječni stupanj: {prosjecni_stupanj:.2f}")
    print("Najveći stupanj:", najveci_stupanj)
    nacrtaj_raspodjelu_stupnjeva(stupnjevi)
    prosjecna_udaljenost, dijametar = udaljenosti_najvece_komponente(graf)
    print(f"Prosječna udaljenost u najvećoj komponenti: {prosjecna_udaljenost:.2f}")
    print("Dijametar najveće komponente:", dijametar)
    grupiranje = nx.average_clustering(graf)
    print(f"Prosječni koeficijent grupiranja: {grupiranje:.4f}")

if __name__ == "__main__":
    main()
