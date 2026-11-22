# Laborator 6 - Sortare cu Insertion Sort sau Merge Sort
import os


def insertion_sort(lista):
    # Luam fiecare element si il punem la locul lui printre cele din stanga
    for i in range(1, len(lista)):
        element = lista[i]
        j = i - 1
        while j >= 0 and lista[j] > element:
            lista[j + 1] = lista[j]
            j = j - 1
        lista[j + 1] = element
    return lista


def merge_sort(lista):
    # O lista cu 0 sau 1 elemente este deja sortata
    if len(lista) <= 1:
        return lista

    # Impartim lista in doua jumatati si le sortam separat
    mijloc = len(lista) // 2
    stanga = merge_sort(lista[:mijloc])
    dreapta = merge_sort(lista[mijloc:])

    # Interclasam cele doua jumatati sortate
    rezultat = []
    i = 0
    j = 0
    while i < len(stanga) and j < len(dreapta):
        if stanga[i] <= dreapta[j]:
            rezultat.append(stanga[i])
            i = i + 1
        else:
            rezultat.append(dreapta[j])
            j = j + 1

    # Adaugam ce a mai ramas dintr-una din jumatati
    rezultat = rezultat + stanga[i:] + dreapta[j:]
    return rezultat


# ----- Programul principal -----

# 1. Verificam daca fisierul exista
if not os.path.exists("date.txt"):
    print("Eroare: fisierul date.txt nu exista.")
else:
    # 2. Citim doar primele doua linii
    with open("date.txt", "r") as fisier:
        linia1 = fisier.readline().strip()
        linia2 = fisier.readline().strip()

    # 3. Transformam numerele din text in numere intregi
    numere = []
    numere_valide = True
    for cuvant in linia1.split():
        try:
            numere.append(int(cuvant))
        except ValueError:
            print("Eroare: '" + cuvant + "' nu este un numar intreg.")
            numere_valide = False
            break

    if numere_valide and len(numere) == 0:
        print("Eroare: prima linie nu contine numere.")
        numere_valide = False

    # 4. Daca numerele sunt bune, alegem algoritmul
    if numere_valide:
        algoritm = linia2.lower()

        if algoritm == "insertion":
            sortate = insertion_sort(numere)
            nume = "Insertion"
        elif algoritm == "merge":
            sortate = merge_sort(numere)
            nume = "Merge"
        else:
            sortate = None
            print("Eroare: algoritmul '" + linia2 + "' nu exista. Alege Insertion sau Merge.")

        # 5. Scriem rezultatul in fisier, sub cele doua linii initiale
        # (rescriem fisierul ca sa nu apara rezultatul de mai multe ori)
        if sortate is not None:
            text = ""
            for numar in sortate:
                text = text + str(numar) + " "

            with open("date.txt", "w") as fisier:
                fisier.write(linia1 + "\n")
                fisier.write(linia2 + "\n")
                fisier.write(nume + ": " + text.strip() + "\n")

            print("Gata! Rezultatul a fost scris in date.txt")
