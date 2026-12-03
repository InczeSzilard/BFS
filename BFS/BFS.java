// BFS (szelessegi bejaras) - a tanari peldakod szerkezete alapjan (Java, NetBeans / VS Code)
// (szomszedsagi matrix, 1-tol indexeles, sor = coada[], p/u mutatok)
//  a) BFS iranyitatlan grafon
//  b) BFS iranyitott grafon
//  c) ket csucs kozotti OSSZES utvonal BFS-sel (iranyitott graf)
//  d) sulyozott elek: legolcsobb es legdragabb utvonal (iranyitatlan graf)
//  e) ugyanez iranyitott grafon
// (az f) vizualizacio a Python valtozatban van)
// A kiirasok ekezet nelkuliek, hogy a VS Code termináljaban se legyen "?" helyettuk.
// NetBeansben tedd a fajl elejere a projekt package sorat; VS Code-ban ne legyen package sor.
// A fajl neve: Bfs.java

import java.util.Scanner;

public class BFS {

    static final int MAX = 20;
    static final int MAXQ = 10000;     // az utvonal-sor maximalis merete

    static int n = 7;
    static String[] nevek = {"", "A", "B", "C", "D", "E", "F", "G", "H", "I", "J"};

    static int[][] grafNO = new int[MAX][MAX];   // iranyitatlan graf
    static int[][] grafO = new int[MAX][MAX];    // iranyitott graf
    static int[][] suly = new int[MAX][MAX];     // elek sulya (koltsege)

    static long ciklusok = 0;          // ciklusszamlalo a tablazathoz
    static boolean kiir = true;        // false -> csak szamol, nem ir ki (idomereshez)

    // ---- a) es b) BFS bejaras ----
    static void bfs(int[][] graf, int start) {
        int[] viz = new int[MAX];
        int[] coada = new int[MAX];
        int p = 1, u = 1;
        coada[1] = start;
        viz[start] = 1;

        StringBuilder sb = new StringBuilder();
        while (p <= u) {
            int v = coada[p++];
            sb.append(nevek[v]).append(' ');
            for (int i = 1; i <= n; i++) {
                ciklusok++;
                if (graf[v][i] == 1 && viz[i] == 0) {
                    u++;
                    coada[u] = i;
                    viz[i] = 1;
                }
            }
        }
        if (kiir) System.out.println(sb);
    }

    // ---- c), d), e) osszes utvonal BFS-sel ----
    // A sorban nem csucsok, hanem RESZUTVONALAK vannak.
    static int[][] ut = new int[MAXQ][MAX];      // ut[k][1..hossz[k]]
    static int[] hossz = new int[MAXQ];
    static int[][] talalt = new int[MAXQ][MAX];  // megtalalt teljes utvonalak
    static int[] talaltHossz = new int[MAXQ];
    static int[] talaltAr = new int[MAXQ];
    static int db = 0;
    static int minAr, maxAr;

    // szerepel-e mar az x csucs a k. reszutvonalban? (kort nem engedunk)
    static boolean benne(int k, int x) {
        for (int j = 1; j <= hossz[k]; j++) {
            ciklusok++;
            if (ut[k][j] == x) return true;
        }
        return false;
    }

    static void utvonalak(int[][] graf, int start, int cel) {
        db = 0;
        minAr = Integer.MAX_VALUE;
        maxAr = -1;
        int p = 1, u = 1;
        ut[1][1] = start;
        hossz[1] = 1;

        while (p <= u) {
            int k = p++;
            int utolso = ut[k][hossz[k]];
            if (utolso == cel) {                     // elertuk a celt -> eltaroljuk
                db++;
                int ar = 0;
                for (int j = 1; j <= hossz[k]; j++) talalt[db][j] = ut[k][j];
                for (int j = 1; j < hossz[k]; j++) ar += suly[ut[k][j]][ut[k][j + 1]];
                talaltHossz[db] = hossz[k];
                talaltAr[db] = ar;
                if (ar < minAr) minAr = ar;
                if (ar > maxAr) maxAr = ar;
                continue;
            }
            for (int i = 1; i <= n; i++) {
                ciklusok++;
                if (graf[utolso][i] == 1 && !benne(k, i)) {
                    if (u + 1 >= MAXQ) { System.out.println("Tul sok utvonal!"); return; }
                    u++;
                    for (int j = 1; j <= hossz[k]; j++) ut[u][j] = ut[k][j];
                    hossz[u] = hossz[k] + 1;
                    ut[u][hossz[u]] = i;
                }
            }
        }
    }

    static String utSzoveg(int k, boolean arral) {
        StringBuilder sb = new StringBuilder();
        for (int j = 1; j <= talaltHossz[k]; j++) {
            sb.append(nevek[talalt[k][j]]);
            if (j < talaltHossz[k]) sb.append(" -> ");
        }
        if (arral) sb.append(" = ").append(talaltAr[k]);
        return sb.toString();
    }

    static void kiirOsszes(boolean arral) {
        if (db == 0) { System.out.println("  Nincs utvonal!"); return; }
        for (int k = 1; k <= db; k++) System.out.println("  " + k + ". " + utSzoveg(k, arral));
    }

    // az OSSZES legolcsobb es legdragabb utvonal (holtverseny eseten tobb is)
    static void kiirMinMax() {
        if (db == 0) return;
        System.out.println("  Legolcsobb utvonal(ak):");
        for (int k = 1; k <= db; k++) if (talaltAr[k] == minAr) System.out.println("    " + utSzoveg(k, true));
        System.out.println("  Legdragabb utvonal(ak):");
        for (int k = 1; k <= db; k++) if (talaltAr[k] == maxAr) System.out.println("    " + utSzoveg(k, true));
    }

    static void el(int a, int b, int s) {
        grafNO[a][b] = grafNO[b][a] = 1;   // iranyitatlan: mindket irany
        grafO[a][b] = 1;                   // iranyitott: csak a -> b
        suly[a][b] = suly[b][a] = s;
    }

    static int beolvas(Scanner sc, String szoveg) {
        System.out.print(szoveg);
        String s = sc.next().trim().toUpperCase();
        int x = s.isEmpty() ? 0 : s.charAt(0) - 'A' + 1;
        if (x < 1 || x > n) { System.out.println("Hibas csucs, A-t hasznalom."); x = 1; }
        return x;
    }

    public static void main(String[] args) {
        // A tanari graf + egy B-F el. Iranyitott valtozatban az el iranya: elso -> masodik.
        el(1, 2, 10);   // A - B
        el(1, 5, 20);   // A - E
        el(2, 3, 15);   // B - C
        el(2, 6, 10);   // B - F  (uj el)
        el(3, 7, 10);   // C - G
        el(7, 4, 25);   // G - D
        el(5, 6, 5);    // E - F
        el(6, 7, 30);   // F - G
        int elekSzama = 8;

        StringBuilder sb = new StringBuilder("Csucsok: ");
        for (int i = 1; i <= n; i++) sb.append(i).append('=').append(nevek[i]).append(' ');
        System.out.println(sb);
        System.out.println("Elek (sullyal), iranyitott grafban az elso -> masodik irany:");
        for (int i = 1; i <= n; i++)
            for (int j = 1; j <= n; j++)
                if (grafO[i][j] == 1) System.out.println("  " + nevek[i] + " -> " + nevek[j] + " = " + suly[i][j]);

        Scanner sc = new Scanner(System.in);
        int start = beolvas(sc, "\nStart csucs (pl. A): ");
        int cel = beolvas(sc, "Cel csucs (pl. D): ");

        System.out.print("\na) BFS iranyitatlan graf, start " + nevek[start] + ": ");
        bfs(grafNO, start);
        System.out.print("b) BFS iranyitott graf, start " + nevek[start] + ": ");
        bfs(grafO, start);

        System.out.println("\nc) Osszes utvonal " + nevek[start] + " -> " + nevek[cel] + " (iranyitott graf):");
        utvonalak(grafO, start, cel);
        kiirOsszes(false);

        System.out.println("\nd) Sulyozott, iranyitatlan graf " + nevek[start] + " -> " + nevek[cel] + ":");
        utvonalak(grafNO, start, cel);
        kiirOsszes(true);
        kiirMinMax();

        System.out.println("\ne) Sulyozott, iranyitott graf " + nevek[start] + " -> " + nevek[cel] + ":");
        utvonalak(grafO, start, cel);
        kiirOsszes(true);
        kiirMinMax();

        // ---- Meres kiiras nelkul (a tablazathoz) ----
        kiir = false;
        ciklusok = 0;
        long t0 = System.nanoTime();
        bfs(grafNO, start);
        bfs(grafO, start);
        long t1 = System.nanoTime();
        utvonalak(grafO, start, cel);       // c)
        utvonalak(grafNO, start, cel);      // d)
        utvonalak(grafO, start, cel);       // e)
        long t2 = System.nanoTime();

        System.out.println("\n--- MERES (kiiras nelkul) ---");
        System.out.println("Bemenet: Nod=" + n + ", nrEdges=" + elekSzama
                + ", start=" + nevek[start] + ", cel=" + nevek[cel]);
        System.out.printf("BFS bejarasok (a+b): %.4f ms%n", (t1 - t0) / 1_000_000.0);
        System.out.printf("Utvonalkereses (c+d+e): %.4f ms%n", (t2 - t1) / 1_000_000.0);
        System.out.printf("Futasi ido osszesen: %.4f ms%n", (t2 - t0) / 1_000_000.0);
        System.out.println("Ciklusok szama: " + ciklusok);
    }
}