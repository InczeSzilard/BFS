// BFS (szelessegi bejaras) - a tanari peldakod szerkezete alapjan
// (szomszedsagi matrix, 1-tol indexeles, sor = coada[], p/u mutatok)
//  a) BFS iranyitatlan grafon
//  b) BFS iranyitott grafon
//  c) ket csucs kozotti OSSZES utvonal BFS-sel (iranyitott graf)
//  d) sulyozott elek: legolcsobb es legdragabb utvonal (iranyitatlan graf)
//  e) ugyanez iranyitott grafon
// (az f) vizualizacio a Python valtozatban van)
// A csucsok nevei szavakkal/betukkel vannak (nevek[]), 1=A, 2=B, ...
// A tanari grafhoz hozzaadtunk egy B-F elt, hogy tobb utvonal legyen.
#include <iostream>
#include <string>
#include <chrono>
using namespace std;

#define MAX 20
#define MAXQ 10000      // az utvonal-sor maximalis merete

int n = 7;
string nevek[] = { "", "A", "B", "C", "D", "E", "F", "G", "H", "I", "J" };

int grafNO[MAX][MAX] = { 0 };   // iranyitatlan graf (NO = neorientat)
int grafO[MAX][MAX] = { 0 };    // iranyitott graf (O = orientat)
int suly[MAX][MAX] = { 0 };     // elek sulya (koltsege)

long long ciklusok = 0;         // ciklusszamlalo a tablazathoz
bool kiir = true;               // false -> csak szamol, nem ir ki (idomereshez)

// ---- a) es b) BFS bejaras ----
void bfs(int graf[MAX][MAX], int start) {
    int viz[MAX] = { 0 };
    int coada[MAX];
    int p = 1, u = 1;
    coada[1] = start;
    viz[start] = 1;

    while (p <= u) {
        int v = coada[p++];
        if (kiir) cout << nevek[v] << " ";
        for (int i = 1; i <= n; i++) {
            ciklusok++;
            if (graf[v][i] && !viz[i]) {
                u++;
                coada[u] = i;
                viz[i] = 1;
            }
        }
    }
    if (kiir) cout << endl;
}

// ---- c), d), e) osszes utvonal BFS-sel ----
// A sorban nem csucsok, hanem RESZUTVONALAK vannak.
int ut[MAXQ][MAX];      // ut[k][1..hossz[k]] = a k. reszutvonal csucsai
int hossz[MAXQ];
int talalt[MAXQ][MAX];  // a megtalalt teljes utvonalak (start -> cel)
int talaltHossz[MAXQ];
int talaltAr[MAXQ];
int db = 0;             // megtalalt utvonalak szama
int minAr, maxAr;

// szerepel-e mar az x csucs a k. reszutvonalban? (kort nem engedunk)
bool benne(int k, int x) {
    for (int j = 1; j <= hossz[k]; j++) {
        ciklusok++;
        if (ut[k][j] == x) return true;
    }
    return false;
}

void utvonalak(int graf[MAX][MAX], int start, int cel) {
    db = 0;
    minAr = 1000000000;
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
            if (graf[utolso][i] && !benne(k, i)) {
                if (u + 1 >= MAXQ) { cout << "Tul sok utvonal!\n"; return; }
                u++;
                for (int j = 1; j <= hossz[k]; j++) ut[u][j] = ut[k][j];
                hossz[u] = hossz[k] + 1;
                ut[u][hossz[u]] = i;
            }
        }
    }
}

void kiirUt(int k, bool arral) {
    for (int j = 1; j <= talaltHossz[k]; j++) {
        cout << nevek[talalt[k][j]];
        if (j < talaltHossz[k]) cout << " -> ";
    }
    if (arral) cout << " = " << talaltAr[k];
    cout << "\n";
}

void kiirOsszes(bool arral) {
    if (db == 0) { cout << "  Nincs utvonal!\n"; return; }
    for (int k = 1; k <= db; k++) { cout << "  " << k << ". "; kiirUt(k, arral); }
}

// az OSSZES legolcsobb es legdragabb utvonal (holtverseny eseten tobb is)
void kiirMinMax() {
    if (db == 0) return;
    cout << "  Legolcsobb utvonal(ak):\n";
    for (int k = 1; k <= db; k++) if (talaltAr[k] == minAr) { cout << "    "; kiirUt(k, true); }
    cout << "  Legdragabb utvonal(ak):\n";
    for (int k = 1; k <= db; k++) if (talaltAr[k] == maxAr) { cout << "    "; kiirUt(k, true); }
}

void el(int a, int b, int s) {
    grafNO[a][b] = grafNO[b][a] = 1;   // iranyitatlan: mindket irany
    grafO[a][b] = 1;                   // iranyitott: csak a -> b
    suly[a][b] = suly[b][a] = s;
}

int beolvas(const string& szoveg) {
    char ch;
    cout << szoveg;
    cin >> ch;
    if (ch >= 'a' && ch <= 'z') ch = ch - 'a' + 'A';
    int x = ch - 'A' + 1;
    if (x < 1 || x > n) { cout << "Hibas csucs, A-t hasznalom.\n"; x = 1; }
    return x;
}

double ms(chrono::high_resolution_clock::time_point a, chrono::high_resolution_clock::time_point b) {
    return chrono::duration<double, milli>(b - a).count();
}

int main() {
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

    cout << "Csucsok: ";
    for (int i = 1; i <= n; i++) cout << i << "=" << nevek[i] << " ";
    cout << "\nElek (sullyal), iranyitott grafban az elso -> masodik irany:\n";
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= n; j++)
            if (grafO[i][j]) cout << "  " << nevek[i] << " -> " << nevek[j] << " = " << suly[i][j] << "\n";

    int start = beolvas("\nStart csucs (pl. A): ");
    int cel = beolvas("Cel csucs (pl. D): ");

    cout << "\na) BFS iranyitatlan graf, start " << nevek[start] << ": ";
    bfs(grafNO, start);
    cout << "b) BFS iranyitott graf, start " << nevek[start] << ": ";
    bfs(grafO, start);

    cout << "\nc) Osszes utvonal " << nevek[start] << " -> " << nevek[cel] << " (iranyitott graf):\n";
    utvonalak(grafO, start, cel);
    kiirOsszes(false);

    cout << "\nd) Sulyozott, iranyitatlan graf " << nevek[start] << " -> " << nevek[cel] << ":\n";
    utvonalak(grafNO, start, cel);
    kiirOsszes(true);
    kiirMinMax();

    cout << "\ne) Sulyozott, iranyitott graf " << nevek[start] << " -> " << nevek[cel] << ":\n";
    utvonalak(grafO, start, cel);
    kiirOsszes(true);
    kiirMinMax();

    // ---- Meres kiiras nelkul (a tablazathoz) ----
    kiir = false;
    ciklusok = 0;
    auto t0 = chrono::high_resolution_clock::now();
    bfs(grafNO, start);
    bfs(grafO, start);
    auto t1 = chrono::high_resolution_clock::now();
    utvonalak(grafO, start, cel);       // c)
    utvonalak(grafNO, start, cel);      // d)
    utvonalak(grafO, start, cel);       // e)
    auto t2 = chrono::high_resolution_clock::now();

    cout << "\n--- MERES (kiiras nelkul) ---\n";
    cout << "Bemenet: Nod=" << n << ", nrEdges=" << elekSzama
        << ", start=" << nevek[start] << ", cel=" << nevek[cel] << "\n";
    cout << "BFS bejarasok (a+b): " << ms(t0, t1) << " ms\n";
    cout << "Utvonalkereses (c+d+e): " << ms(t1, t2) << " ms\n";
    cout << "Futasi ido osszesen: " << ms(t0, t2) << " ms\n";
    cout << "Ciklusok szama: " << ciklusok << "\n";
    return 0;
}