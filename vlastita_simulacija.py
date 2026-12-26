def pronadi_korijen(roditelj, vrh):
    while roditelj[vrh] != vrh:
        roditelj[vrh] = roditelj[roditelj[vrh]]
        vrh = roditelj[vrh]

    return vrh


def spoji_komponente(roditelj, velicina, prvi, drugi):
    prvi_korijen = pronadi_korijen(roditelj, prvi)
    drugi_korijen = pronadi_korijen(roditelj, drugi)

    if prvi_korijen == drugi_korijen:
        return velicina[prvi_korijen]

    if velicina[prvi_korijen] < velicina[drugi_korijen]:
        prvi_korijen, drugi_korijen = drugi_korijen, prvi_korijen

    roditelj[drugi_korijen] = prvi_korijen
    velicina[prvi_korijen] += velicina[drugi_korijen]

    return velicina[prvi_korijen]

def simuliraj_obrnutim_redom(susjedi, redoslijed):
    roditelj = {}
    velicina = {}
    velicine = [0] * (len(redoslijed) + 1)
    najveca = 0

    for k in range(len(redoslijed) - 1, -1, -1):
        vrh = redoslijed[k]
        roditelj[vrh] = vrh
        velicina[vrh] = 1
        najveca = max(najveca, 1)

        for susjed in susjedi[vrh]:
            if susjed in roditelj:
                spojena = spoji_komponente(roditelj, velicina, vrh, susjed)
                najveca = max(najveca, spojena)

        velicine[k] = najveca

    return velicine


def main():
    susjedi = {
        "A": ["B", "C"],
        "B": ["A", "C"],
        "C": ["A", "B", "D"],
        "D": ["C", "E", "F"],
        "E": ["D", "F"],
        "F": ["D", "E"],
    }

    prvo_a = ["A", "C", "B", "D", "E", "F"]
    prvo_c = ["C", "A", "B", "D", "E", "F"]

    velicine_a = simuliraj_obrnutim_redom(susjedi, prvo_a)
    velicine_c = simuliraj_obrnutim_redom(susjedi, prvo_c)
    ocekivano_a = [6, 5, 3, 3, 2, 1, 0]
    ocekivano_c = [6, 3, 3, 3, 2, 1, 0]

    if velicine_a != ocekivano_a or velicine_c != ocekivano_c:
        print("Rezultat simulacije razlikuje se od ručnog primjera.")
        return

    print("Prvo uklonjen A:", velicine_a)
    print("Prvo uklonjen C:", velicine_c)

if __name__ == "__main__":
    main()
