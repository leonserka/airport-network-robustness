# Graf algoritmi – tema 12

**Koliko zračnih luka treba zatvoriti da se svijet raspadne?**

Seminar uspoređuje povezanost povijesne mreže izravnih zračnih ruta pri slučajnom uklanjanju luka i pri uklanjanju prema početnom stupnju ili međupoloženosti. Prag je prvi korak u kojem najveća povezana komponenta padne na 50 % ili manje početne veličine.

## Priprema

Projekt je provjeren s Pythonom 3.14.7, NetworkX-om 3.7 i Matplotlibom 3.11.2. U PowerShellu iz mape projekta instaliraj biblioteke:

```powershell
py -m pip install networkx==3.7 matplotlib==3.11.2
```

Mapa `data/` sadrži OpenFlights datoteke `airports.dat`, `routes.dat` i priloženu licencu. Podaci o rutama predstavljaju povijesni skup s posljednjim ažuriranjima u lipnju 2014. [OpenFlights, opis podataka i licence](https://openflights.org/data) · [Revizija korištenih datoteka](https://github.com/jpatokal/openflights/tree/2e38b7b630b1ad1341e36357ede6eb8b8247d544/data)

## Pokretanje

```powershell
py -X utf8 .\pregled_podataka.py
py -X utf8 .\izgradi_graf.py
py -X utf8 .\mjere_mreze.py
py -X utf8 .\slucajne_mreze.py
py -X utf8 .\histogrami_slucajnih_mreza.py
py -X utf8 .\vlastita_simulacija.py
py -X utf8 .\simulacija_uklanjanja.py
py -X utf8 .\ponovi_slucajno.py
```

| Skripta | Što radi |
| --- | --- |
| `pregled_podataka.py` | Prebrojava luke i rute te provjerava jesu li ID-jevi polazišta i odredišta u popisu luka. |
| `izgradi_graf.py` | Od prihvaćenih izravnih ruta gradi neusmjereni, netežinski graf, ispisuje broj vrhova i bridova te crta `mreza_zracnih_luka.png`. |
| `mjere_mreze.py` | Računa mjere mreže i sprema `raspodjela_stupnjeva.png`. |
| `slucajne_mreze.py` | Generira 100 mreža G(n, m). Procjenjuje udaljenost BFS-om iz 100 polazišta i računa grupiranje. Sprema `rezultati_slucajnih_mreza.csv`. |
| `histogrami_slucajnih_mreza.py` | Čita prethodni CSV i crta `histogram_udaljenost.png` i `histogram_grupiranje.png`. |
| `vlastita_simulacija.py` | Sadrži samostalni Union–Find algoritam i provjerava ga na ručnom grafu sa šest vrhova. |
| `simulacija_uklanjanja.py` | Uspoređuje Union–Find i NetworkX korak po korak na tri redoslijeda uklanjanja, ispisuje pragove i vremena te sprema `krivulje_robusnosti.png`. |
| `ponovi_slucajno.py` | Ponavlja slučajno uklanjanje za sjemena 42–61 i sprema `pragovi_slucajnog_uklanjanja.csv`. |

Skripte čitaju podatke iz `data/` i spremaju CSV-ove i PNG slike u `datoteke/`. Ponovnim pokretanjem skripte pripadajući se rezultati ponovno zapisuju. U istoj su mapi [prikaz cijele mreže](datoteke/mreza_zracnih_luka.png) i [PDF izvještaj](datoteke/Graf_algoritmi_seminar_Leon_Serka.pdf).

## Provjera rezultata

- Stvarni graf ima 3.214 vrhova i 18.858 bridova, a najveća početna komponenta ima 3.188 vrhova. Prag je 1.594.
- Prag je dosegnut nakon 1.241 uklonjene luke u slučajnom pokusu sa sjemenom 42, nakon 263 uklanjanja prema stupnju i nakon 207 uklanjanja prema međupoloženosti.
- Vlastiti algoritam i NetworkX trebaju dati jednak niz od 3.215 vrijednosti za svaki od triju redoslijeda. Ispisana vremena ovise o računalu i učitanju sustava.
