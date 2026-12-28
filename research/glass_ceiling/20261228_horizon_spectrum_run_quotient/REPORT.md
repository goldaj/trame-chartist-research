# Quotient combinatoire du spectre signé

8 188 mots binaires exhaustifs (n=2..12), 14 762 comparaisons exactes avec formules de compositions et deux replays identiques. Aucun marché ni fit. [Protocole avant résultat](PROTOCOL.md), [code](run.js), [agrégats](metrics.json).

Pour s premier signe, K nombre de transitions et r longueur du premier run : si r=n, K=0. Sinon la transition à la position r est obligatoire et les K−1 autres transitions se placent dans les n−r−1 interstices suivants, d'où C(n−r−1,K−1). Il y a donc, par signe, 1 + n(n−1)/2 états, et au total 2+n(n−1). Si l'on ajoute B (nombre de 1), les K runs restants sont de longueurs strictement positives. Soient a (runs de 1), b (runs de 0), U=B−sr, V=n−r−U. Nombre de mots réalisant le quadruplet = comp(U,a)·comp(V,b), avec comp(v,k)=C(v−1,k−1) et convention comp(0,0)=1 ; autres cas impossibles à zéro. Cette formule tient compte du rang sans le compter comme information indépendante d'un mot déjà entièrement spécifié.

| n | Mots | Nominal (s,K,r) | Légal | Nominal (s,B,K,r) | Légal | Multiplicité max du quadruplet |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 4 | 8 | 4 | 24 | 4 | 1 |
| 3 | 8 | 18 | 8 | 72 | 8 | 1 |
| 4 | 16 | 32 | 14 | 160 | 16 | 1 |
| 5 | 32 | 50 | 22 | 300 | 30 | 2 |
| 6 | 64 | 72 | 32 | 504 | 52 | 3 |
| 7 | 128 | 98 | 44 | 784 | 84 | 4 |
| 8 | 256 | 128 | 58 | 1152 | 128 | 6 |
| 9 | 512 | 162 | 74 | 1620 | 186 | 12 |
| 10 | 1024 | 200 | 92 | 2200 | 260 | 20 |
| 11 | 2048 | 242 | 112 | 2904 | 352 | 36 |
| 12 | 4096 | 288 | 134 | 3744 | 464 | 60 |

Pour n=8, le JOINT du spectre avait 128 cellules nominales, **58 réalisables**, 54,6875 % de masse uniforme nominale sur des états impossibles. Un prior uniforme sur les mots engendre des masses différentes sur les 58 états, avec multiplicité 1 à 20. Si B est ajouté, les 256 mots donnent 128 quadruplets réalisables sur 1 152 nominaux, multiplicité max 6. Le simple fait de combiner des champs augmente artificiellement le nombre nominal de paramètres. Cela ne démontre ni l'optimalité du prior uniforme sur mots, ni un gain de direction, et aucun retuning du spectre n'est effectué. Pas de nouvelle mesure BA, réserve fermée.
