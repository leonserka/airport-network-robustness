import csv

import matplotlib.pyplot as plt

from pregled_podataka import DATOTEKE, putanja_izlaza


def ucitaj_rezultate():
    udaljenosti = []
    grupiranja = []

    putanja = DATOTEKE / "rezultati_slucajnih_mreza.csv"
    with putanja.open(encoding="utf-8", newline="") as datoteka:
        for red in csv.DictReader(datoteka):
            udaljenosti.append(float(red["udaljenost"]))
            grupiranja.append(float(red["grupiranje"]))

    return udaljenosti, grupiranja


def nacrtaj_histogram(vrijednosti, stvarna_vrijednost, oznaka, naziv_datoteke):
    slika, (pregled, detalj) = plt.subplots(1, 2, figsize=(10, 4), sharey=True)

    for os in (pregled, detalj):
        os.hist(vrijednosti, bins=12, color="#36556d", edgecolor="white")
        os.set_xlabel(oznaka)

    pregled.axvline(
        stvarna_vrijednost,
        color="#b13d32",
        linestyle="--",
        label="Stvarna mreža",
    )
    pregled.set_title("Usporedba sa stvarnom mrežom")
    pregled.set_ylabel("Broj slučajnih mreža")
    pregled.legend()
    detalj.set_title("Uvećan prikaz 100 slučajnih mreža")

    slika.tight_layout()
    slika.savefig(putanja_izlaza(naziv_datoteke), dpi=300)
    plt.close(slika)


def main():
    udaljenosti, grupiranja = ucitaj_rezultate()

    nacrtaj_histogram(
        udaljenosti, 3.958530, "Prosječna udaljenost", "histogram_udaljenost.png"
    )
    nacrtaj_histogram(
        grupiranja, 0.491773, "Koeficijent grupiranja", "histogram_grupiranje.png"
    )


if __name__ == "__main__":
    main()
