# Laborator 6 - Algoritmi de sortare

Aplicație Python care sortează crescător o listă de numere întregi folosind unul dintre cei doi algoritmi implementați:

- **Insertion Sort**
- **Merge Sort**

Algoritmul se alege la fiecare rulare din fișierul `date.txt`. Nu sunt folosite `sorted()` sau `list.sort()`.

## Format `date.txt`

- linia 1: numerele întregi, separate prin spații
- linia 2: numele algoritmului (`Insertion` sau `Merge`)

Exemplu:

```
7 8 2 3 4 5
Merge
```

## Rulare

```
python main.py
```

După rulare, rezultatul este adăugat în același fișier, sub datele de intrare:

```
7 8 2 3 4 5
Merge
Merge: 2 3 4 5 7 8
```

La rulări repetate, rezultatul anterior este înlocuit, nu duplicat.

## Verificări

Programul afișează un mesaj clar dacă:

- fișierul `date.txt` nu există;
- prima linie este goală sau conține valori care nu sunt numere întregi;
- algoritmul indicat nu este implementat.

## Organizarea activității

Planificarea și urmărirea implementării au fost făcute în Jira, într-un proiect Kanban numit **Laborator 6** (task-uri pentru fiecare algoritm, pentru citirea/scrierea fișierului și un Bug descoperit la verificare).
