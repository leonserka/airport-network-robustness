import csv
import random
from statistics import mean

from izgradi_graf import izgradi_graf
from pregled_podataka import putanja_izlaza, ucitaj_luke
from simulacija_uklanjanja import pronadi_prag, simuliraj_uklanjanje


def slucajni_prag(graf, sjeme):
    redoslijed = list(graf.nodes())
    random.Random(sjeme).shuffle(redoslijed)

    velicine = simuliraj_uklanjanje(graf, redoslijed)
    return pronadi_prag(velicine)


def main():
    luke, _ = ucitaj_luke()
    graf = izgradi_graf(luke)
    rezultati = []

    for sjeme in range(42, 62):
        broj_uklonjenih, velicina = slucajni_prag(graf, sjeme)
        udio = 100 * broj_uklonjenih / graf.number_of_nodes()

        rezultati.append((sjeme, broj_uklonjenih, udio, velicina))
        print(f"Sjeme {sjeme}: {broj_uklonjenih} luka do praga")

    putanja = putanja_izlaza("pragovi_slucajnog_uklanjanja.csv")
    with putanja.open("w", encoding="utf-8", newline="") as datoteka:
        pisac = csv.writer(datoteka)
        pisac.writerow(["sjeme", "uklonjeno_luka", "udio_uklonjenih_pct", "najveca_komponenta"])
        pisac.writerows(rezultati)

    brojevi = [red[1] for red in rezultati]

    print(f"\nMinimum: {min(brojevi)}")
    print(f"Prosjek: {mean(brojevi):.2f}")
    print(f"Maksimum: {max(brojevi)}")


if __name__ == "__main__":
    main()
