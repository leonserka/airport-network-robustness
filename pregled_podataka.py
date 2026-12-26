import csv
from pathlib import Path


PROJEKT = Path(__file__).resolve().parent
PODACI = PROJEKT / "data"
DATOTEKE = PROJEKT / "datoteke"


def putanja_izlaza(naziv_datoteke):
    DATOTEKE.mkdir(exist_ok=True)
    return DATOTEKE / naziv_datoteke


def ucitaj_luke():
    luke = set()
    broj_zapisa = 0

    with (PODACI / "airports.dat").open(encoding="utf-8", newline="") as datoteka:
        for red in csv.reader(datoteka):
            broj_zapisa += 1
            luke.add(red[0])

    return luke, broj_zapisa


def pregledaj_rute(luke):
    broj_ruta = 0
    broj_izravnih = 0
    bez_id = 0
    nepoznat_id = 0
    izravne_s_poznatim_id = 0

    with (PODACI / "routes.dat").open(encoding="utf-8", newline="") as datoteka:
        for red in csv.reader(datoteka):
            broj_ruta += 1

            polaziste = red[3]
            odrediste = red[5]
            izravna = red[7] == "0"

            if izravna:
                broj_izravnih += 1

            if polaziste in ("", r"\N") or odrediste in ("", r"\N"):
                bez_id += 1
            elif polaziste not in luke or odrediste not in luke:
                nepoznat_id += 1
            elif izravna:
                izravne_s_poznatim_id += 1

    return broj_ruta, broj_izravnih, bez_id, nepoznat_id, izravne_s_poznatim_id


def main():
    luke, broj_zapisa_luka = ucitaj_luke()
    broj_ruta, broj_izravnih, bez_id, nepoznat_id, izravne_s_poznatim_id = pregledaj_rute(luke)

    print("Broj zapisa luka:", broj_zapisa_luka)
    print("Broj različitih ID-jeva luka:", len(luke))
    print("Broj zapisa ruta:", broj_ruta)
    print("Broj izravnih ruta:", broj_izravnih)
    print("Rute kojima nedostaje ID:", bez_id)
    print("Rute s ID-jem kojeg nema u popisu luka:", nepoznat_id)
    print("Izravne rute s oba ID-ja u popisu luka:", izravne_s_poznatim_id)


if __name__ == "__main__":
    main()
