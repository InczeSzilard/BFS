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
        sorrend.append(v)
        for i in range(1, n + 1):
            ciklusok += 1
            if graf[v][i] and not viz[i]:
                u += 1
                coada[u] = i
                viz[i] = 1
    if kiir:
        print(" ".join(nevek[x] for x in sorrend))
    return sorrend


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


def rajzol_grafok(start, fajlnev="bfs_grafok.png"):
    """f) Az irányítatlan és az irányított gráf rajza, a BFS bejárási sorrenddel."""
    import matplotlib.pyplot as plt
    global kiir
    regi = kiir
    kiir = False
    fig, axok = plt.subplots(1, 2, figsize=(13, 5.5))
    for ax, graf, cim, betu in [(axok[0], grafNO, "Irányítatlan gráf", "a"),
                                (axok[1], grafO, "Irányított gráf", "b")]:
        sorrend = bfs(graf, start)
        hanyadik = {v: k for k, v in enumerate(sorrend, start=1)}
        for a in range(1, n + 1):
            for b in range(1, n + 1):
                if not graf[a][b] or (graf is grafNO and b < a):
                    continue
                (x1, y1), (x2, y2) = POZ[a], POZ[b]
                if graf is grafO:
                    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                                arrowprops=dict(arrowstyle="-|>", color="#455a64", lw=2,
                                                shrinkA=18, shrinkB=18, mutation_scale=20), zorder=1)
                else:
                    ax.plot([x1, x2], [y1, y2], color="#455a64", lw=2, zorder=1)
                ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.1, str(suly[a][b]), fontsize=10, ha="center",
                        bbox=dict(boxstyle="round", fc="white", ec="none"), zorder=3)
        for v in range(1, n + 1):
            ax.scatter(*POZ[v], s=900, c="#fdd835" if v == start else "#90caf9",
                       edgecolors="black", linewidths=1.5, zorder=2)
            ax.text(*POZ[v], nevek[v], ha="center", va="center", fontsize=12, weight="bold", zorder=4)
            if v in hanyadik:   # BFS sorszám a csúcs mellett
                ax.text(POZ[v][0] + 0.22, POZ[v][1] + 0.22, str(hanyadik[v]), fontsize=9, color="white",
                        ha="center", va="center", weight="bold",
                        bbox=dict(boxstyle="circle", fc="#e53935", ec="none"), zorder=5)
        ax.set_title(f"{betu}) {cim} – BFS {nevek[start]}-ból: " + " ".join(nevek[x] for x in sorrend)
                     + "\n(piros szám = hányadikként érte el a BFS)")
        ax.axis("off")
        ax.margins(0.12)
    plt.tight_layout()
    plt.savefig(fajlnev, dpi=110)
    plt.show()
    kiir = regi


def _rajz_ut(ax, graf, ut, szin, start, cel):
    """Egy gráf kirajzolása, benne egy útvonal kiemelve."""
    ut_el = {(ut[j], ut[j + 1]) for j in range(len(ut) - 1)}
    if graf is grafNO:
        ut_el |= {(b, a) for a, b in ut_el}
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            if not graf[a][b] or (graf is grafNO and b < a):
                continue
            benne_van = (a, b) in ut_el
            c_, w_ = (szin, 4) if benne_van else ("#bdbdbd", 1.3)
            (x1, y1), (x2, y2) = POZ[a], POZ[b]
            if graf is grafO:
                ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                            arrowprops=dict(arrowstyle="-|>", color=c_, lw=w_,
                                            shrinkA=14, shrinkB=14, mutation_scale=14), zorder=1)
            else:
                ax.plot([x1, x2], [y1, y2], color=c_, lw=w_, zorder=1)
            ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.12, str(suly[a][b]), fontsize=8, ha="center",
                    color="black" if benne_van else "#9e9e9e",
                    bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none"), zorder=3)
    for v in range(1, n + 1):
        ax.scatter(*POZ[v], s=450, c="#fdd835" if v in (start, cel) else "#90caf9",
                   edgecolors="black", linewidths=1.2, zorder=2)
        ax.text(*POZ[v], nevek[v], ha="center", va="center", fontsize=9, weight="bold", zorder=4)
    ax.axis("off")
    ax.margins(0.1)


def rajzol_osszes_utvonal(start, cel, fajlnev="bfs_utvonalak.png"):
    """f) AZ ÖSSZES útvonal külön gráfrajzon: felső sor irányítatlan (d), alsó sor irányított (c, e).
    Zöld = legolcsóbb, piros = legdrágább, kék = a többi útvonal."""
    import matplotlib.pyplot as plt
    global talalt, min_ar, max_ar
    sorok = []
    for graf, cim in [(grafNO, "d) Irányítatlan"), (grafO, "c), e) Irányított")]:
        utvonalak(graf, start, cel)
        sorok.append((graf, cim, list(talalt), min_ar, max_ar))
    oszlop = max(1, max(len(sor[2]) for sor in sorok))
    fig, axok = plt.subplots(2, oszlop, figsize=(4.2 * oszlop, 8), squeeze=False)
    for r, (graf, cim, lista, mn, mx) in enumerate(sorok):
        for k in range(oszlop):
            ax = axok[r][k]
            if k >= len(lista):
                ax.axis("off")
                continue
            ut, ar = lista[k]
            if ar == mn:
                szin, cimke = "#43a047", " – LEGOLCSÓBB"
            elif ar == mx:
                szin, cimke = "#e53935", " – LEGDRÁGÁBB"
            else:
                szin, cimke = "#1e88e5", ""
            _rajz_ut(ax, graf, ut, szin, start, cel)
            ax.set_title(f"{cim}, {k + 1}. útvonal{cimke}\n"
                         + " -> ".join(nevek[x] for x in ut) + f" = {ar}",
                         fontsize=9, color=szin if cimke else "black")
    plt.tight_layout()
    plt.savefig(fajlnev, dpi=110)
    plt.show()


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
        olcso_irany = set(olcso_el)   # a legolcsóbb útvonal haladási iránya
        draga_el = {(u[j], u[j + 1]) for u in draga for j in range(len(u) - 1)}
        if graf is grafNO:   # irányítatlan: mindkét irány számít
            olcso_el |= {(b, a) for a, b in olcso_el}
            draga_el |= {(b, a) for a, b in draga_el}
        for a in range(1, n + 1):
            for b in range(1, n + 1):
                if not graf[a][b] or (graf is grafNO and b < a):
                    continue
                # Melyik útvonal(ak)ban van benne az él? A közös élre két párhuzamos
                # vonal kerül (zöld és piros), így mindkét útvonal végig látszik.
                szinek_el = []
                if (a, b) in olcso_el:
                    szinek_el.append("#43a047")
                if (a, b) in draga_el:
                    szinek_el.append("#e53935")
                (x1, y1), (x2, y2) = POZ[a], POZ[b]
                # a közös élt a legolcsóbb útvonal haladási irányába fordítjuk,
                # így a zöld vonal mindig ugyanazon az oldalon marad
                if len(szinek_el) == 2 and (b, a) in olcso_irany and (a, b) not in olcso_irany:
                    (x1, y1), (x2, y2) = (x2, y2), (x1, y1)
                if not szinek_el:
                    rajz = [("#9e9e9e", 1.5, 0.0)]
                elif len(szinek_el) == 1:
                    rajz = [(szinek_el[0], 4, 0.0)]
                else:
                    rajz = [(szinek_el[0], 3.5, -0.06), (szinek_el[1], 3.5, 0.06)]
                hossz_ = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
                nx, ny = -(y2 - y1) / hossz_, (x2 - x1) / hossz_   # merőleges irány az eltoláshoz
                for szin, vast, d in rajz:
                    ox, oy = nx * d, ny * d
                    if graf is grafO:
                        ax.annotate("", xy=(x2 + ox, y2 + oy), xytext=(x1 + ox, y1 + oy),
                                    arrowprops=dict(arrowstyle="-|>", color=szin, lw=vast,
                                                    shrinkA=18, shrinkB=18, mutation_scale=18), zorder=1)
                    else:
                        ax.plot([x1 + ox, x2 + ox], [y1 + oy, y2 + oy], color=szin, lw=vast,
                                solid_capstyle="butt", zorder=1)
                tav = 0.17 if len(szinek_el) == 2 else 0.1
                ax.text((x1 + x2) / 2, (y1 + y2) / 2 + tav, str(suly[a][b]), fontsize=10,
                        ha="center", bbox=dict(boxstyle="round", fc="white", ec="none"), zorder=3)
        for v in range(1, n + 1):
            kiemelt = v in (start, cel)
            ax.scatter(*POZ[v], s=900, c="#fdd835" if kiemelt else "#90caf9",
                       edgecolors="black", linewidths=1.5, zorder=2)
            ax.text(*POZ[v], nevek[v], ha="center", va="center", fontsize=12, weight="bold", zorder=4)
        ax.set_title(f"{cim}: {nevek[start]} -> {nevek[cel]}\n"
                     f"zöld = legolcsóbb ({min_ar}), piros = legdrágább ({max_ar})\n"
                     f"közös él = zöld és piros vonal egymás mellett", fontsize=11)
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

    # f) rajzok: 1) a két gráf a BFS sorrenddel, 2) legolcsóbb / legdrágább útvonalak,
    #            3) az ÖSSZES útvonal külön-külön
    rajzol_grafok(start)
    rajzol(start, cel)
    rajzol_osszes_utvonal(start, cel)


if __name__ == "__main__":
    main()