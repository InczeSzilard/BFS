# -*- coding: utf-8 -*-
# BFS (szélességi bejárás) - a tanári példakód szerkezete alapján (Python)
# (szomszédsági mátrix, 1-től indexelés, sor = coada[], p/u mutatók)
#  a) BFS irányítatlan gráfon
#  b) BFS irányított gráfon
#  c) két csúcs közötti ÖSSZES útvonal BFS-sel (irányított gráf)
#  d) súlyozott élek: legolcsóbb és legdrágább útvonal (irányítatlan gráf)
#  e) ugyanez irányított gráfon
#  f) vizualizáció (matplotlib)
# A csúcsok nevei betűkkel vannak (nevek), 1=A, 2=B, ...
# A tanári gráfhoz hozzáadtunk egy B-F élt, hogy több útvonal legyen.
# Thonny / Google Colab: a rajzhoz kell a matplotlib.

import time

MAX = 20
MAXQ = 10000          # az útvonal-sor maximális mérete

n = 7
nevek = ["", "A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]

grafNO = [[0] * MAX for _ in range(MAX)]   # irányítatlan gráf
grafO = [[0] * MAX for _ in range(MAX)]    # irányított gráf
suly = [[0] * MAX for _ in range(MAX)]     # élek súlya (költsége)

ciklusok = 0          # ciklusszámláló a táblázathoz
kiir = True           # False -> csak számol, nem ír ki (időméréshez)


# ---- a) és b) BFS bejárás ----
def bfs(graf, start):
    global ciklusok
    viz = [0] * MAX
    coada = [0] * MAX
    p = u = 1
    coada[1] = start
    viz[start] = 1
    sorrend = []

    while p <= u:
        v = coada[p]
        p += 1
        sorrend.append(nevek[v])
        for i in range(1, n + 1):
            ciklusok += 1
            if graf[v][i] and not viz[i]:
                u += 1
                coada[u] = i
                viz[i] = 1
    if kiir:
        print(" ".join(sorrend))


# ---- c), d), e) összes útvonal BFS-sel ----
# A sorban nem csúcsok, hanem RÉSZÚTVONALAK vannak.
talalt = []           # a megtalált teljes útvonalak: (csúcslista, ár)
min_ar = 0
max_ar = 0


def benne(ut, x):
    """Szerepel-e már az x csúcs a részútvonalban? (kört nem engedünk)"""
    global ciklusok
    for j in range(len(ut)):
        ciklusok += 1
        if ut[j] == x:
            return True
    return False


def utvonalak(graf, start, cel):
    global ciklusok, talalt, min_ar, max_ar
    talalt = []
    min_ar = 10 ** 9
    max_ar = -1
    coada = [[start]]          # a sor elemei részútvonalak
    p = 0

    while p < len(coada):
        ut = coada[p]
        p += 1
        utolso = ut[-1]
        if utolso == cel:                       # elértük a célt -> eltároljuk
            ar = 0
            for j in range(len(ut) - 1):
                ar += suly[ut[j]][ut[j + 1]]
            talalt.append((ut, ar))
            min_ar = min(min_ar, ar)
            max_ar = max(max_ar, ar)
            continue
        for i in range(1, n + 1):
            ciklusok += 1
            if graf[utolso][i] and not benne(ut, i):
                if len(coada) + 1 >= MAXQ:
                    print("Túl sok útvonal!")
                    return
                coada.append(ut + [i])


def ut_szoveg(ut, ar=None):
    s = " -> ".join(nevek[x] for x in ut)
    return s if ar is None else f"{s} = {ar}"


def kiir_osszes(arral):
    if not talalt:
        print("  Nincs útvonal!")
        return
    for k, (ut, ar) in enumerate(talalt, start=1):
        print(f"  {k}. " + ut_szoveg(ut, ar if arral else None))


def kiir_min_max():
    """Az ÖSSZES legolcsóbb és legdrágább útvonal (holtverseny esetén több is)."""
    if not talalt:
        return
    print("  Legolcsóbb útvonal(ak):")
    for ut, ar in talalt:
        if ar == min_ar:
            print("    " + ut_szoveg(ut, ar))
    print("  Legdrágább útvonal(ak):")
    for ut, ar in talalt:
        if ar == max_ar:
            print("    " + ut_szoveg(ut, ar))


def el(a, b, s):
    grafNO[a][b] = grafNO[b][a] = 1     # irányítatlan: mindkét irány
    grafO[a][b] = 1                     # irányított: csak a -> b
    suly[a][b] = suly[b][a] = s


def beolvas(szoveg):
    ch = input(szoveg).strip().upper()[:1]
    x = ord(ch) - ord("A") + 1 if ch else 0
    if x < 1 or x > n:
        print("Hibás csúcs, A-t használom.")
        x = 1
    return x


# ---- f) VIZUALIZÁCIÓ ----
POZ = {1: (0, 1), 2: (1.5, 1.6), 3: (3, 1.6), 4: (5.5, 0.6), 5: (0.5, -0.6), 6: (2, -0.4), 7: (4, 0.6)}


def rajzol(start, cel, fajlnev="bfs_graf.png"):
    import matplotlib.pyplot as plt
    global talalt, min_ar, max_ar
    fig, axok = plt.subplots(1, 2, figsize=(13, 5.5))
    for ax, graf, cim in [(axok[0], grafNO, "d) Irányítatlan gráf"),
                          (axok[1], grafO, "e) Irányított gráf")]:
        utvonalak(graf, start, cel)
        olcso = [ut for ut, ar in talalt if ar == min_ar]
        draga = [ut for ut, ar in talalt if ar == max_ar]
        olcso_el = {(u[j], u[j + 1]) for u in olcso for j in range(len(u) - 1)}
        draga_el = {(u[j], u[j + 1]) for u in draga for j in range(len(u) - 1)}
        if graf is grafNO:   # irányítatlan: mindkét irány számít
            olcso_el |= {(b, a) for a, b in olcso_el}
            draga_el |= {(b, a) for a, b in draga_el}
        for a in range(1, n + 1):
            for b in range(1, n + 1):
                if not graf[a][b] or (graf is grafNO and b < a):
                    continue
                if (a, b) in olcso_el and (a, b) in draga_el:
                    szin, vast = "#8e24aa", 4
                elif (a, b) in olcso_el:
                    szin, vast = "#43a047", 4
                elif (a, b) in draga_el:
                    szin, vast = "#e53935", 4
                else:
                    szin, vast = "#9e9e9e", 1.5
                (x1, y1), (x2, y2) = POZ[a], POZ[b]
                if graf is grafO:
                    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                                arrowprops=dict(arrowstyle="-|>", color=szin, lw=vast,
                                                shrinkA=18, shrinkB=18, mutation_scale=18), zorder=1)
                else:
                    ax.plot([x1, x2], [y1, y2], color=szin, lw=vast, zorder=1)
                ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.1, str(suly[a][b]), fontsize=10,
                        ha="center", bbox=dict(boxstyle="round", fc="white", ec="none"), zorder=3)
        for v in range(1, n + 1):
            kiemelt = v in (start, cel)
            ax.scatter(*POZ[v], s=900, c="#fdd835" if kiemelt else "#90caf9",
                       edgecolors="black", linewidths=1.5, zorder=2)
            ax.text(*POZ[v], nevek[v], ha="center", va="center", fontsize=12, weight="bold", zorder=4)
        ax.set_title(f"{cim}: {nevek[start]} -> {nevek[cel]}\n"
                     f"zöld = legolcsóbb ({min_ar}), piros = legdrágább ({max_ar}), lila = közös él")
        ax.axis("off")
        ax.margins(0.12)
    plt.tight_layout()
    plt.savefig(fajlnev, dpi=110)
    plt.show()


def main():
    global kiir, ciklusok
    # A tanári gráf + egy B-F él. Irányított változatban az él iránya: első -> második.
    el(1, 2, 10)   # A - B
    el(1, 5, 20)   # A - E
    el(2, 3, 15)   # B - C
    el(2, 6, 10)   # B - F  (új él)
    el(3, 7, 10)   # C - G
    el(7, 4, 25)   # G - D
    el(5, 6, 5)    # E - F
    el(6, 7, 30)   # F - G
    elek_szama = 8

    print("Csúcsok: " + " ".join(f"{i}={nevek[i]}" for i in range(1, n + 1)))
    print("Élek (súllyal), irányított gráfban az első -> második irány:")
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if grafO[i][j]:
                print(f"  {nevek[i]} -> {nevek[j]} = {suly[i][j]}")

    start = beolvas("\nStart csúcs (pl. A): ")
    cel = beolvas("Cél csúcs (pl. D): ")

    print(f"\na) BFS irányítatlan gráf, start {nevek[start]}: ", end="")
    bfs(grafNO, start)
    print(f"b) BFS irányított gráf, start {nevek[start]}: ", end="")
    bfs(grafO, start)

    print(f"\nc) Összes útvonal {nevek[start]} -> {nevek[cel]} (irányított gráf):")
    utvonalak(grafO, start, cel)
    kiir_osszes(False)

    print(f"\nd) Súlyozott, irányítatlan gráf {nevek[start]} -> {nevek[cel]}:")
    utvonalak(grafNO, start, cel)
    kiir_osszes(True)
    kiir_min_max()

    print(f"\ne) Súlyozott, irányított gráf {nevek[start]} -> {nevek[cel]}:")
    utvonalak(grafO, start, cel)
    kiir_osszes(True)
    kiir_min_max()

    # ---- Mérés kiírás nélkül (a táblázathoz) ----
    kiir = False
    ciklusok = 0
    t0 = time.perf_counter()
    bfs(grafNO, start)
    bfs(grafO, start)
    t1 = time.perf_counter()
    utvonalak(grafO, start, cel)     # c)
    utvonalak(grafNO, start, cel)    # d)
    utvonalak(grafO, start, cel)     # e)
    t2 = time.perf_counter()

    print("\n--- MÉRÉS (kiírás nélkül) ---")
    print(f"Bemenet: Nod={n}, nrEdges={elek_szama}, start={nevek[start]}, cel={nevek[cel]}")
    print(f"BFS bejárások (a+b): {(t1 - t0) * 1000:.4f} ms")
    print(f"Útvonalkeresés (c+d+e): {(t2 - t1) * 1000:.4f} ms")
    print(f"Futási idő összesen: {(t2 - t0) * 1000:.4f} ms")
    print(f"Ciklusok száma: {ciklusok}")

    # f) rajz
    rajzol(start, cel)


if __name__ == "__main__":
    main()