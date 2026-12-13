# H+1 · Le retournement certifié est possible dans 17 signes, mais rare dans le témoin uniforme

| État dont on mémorise le dernier signe non nul | Longueur minimale d’un retournement | Mots de longueur 17 où il survient |
|---|---:|---:|
| Déterminant non nul (zéro ignoré) | 5 | 52,697394 % |
| `|D| ≥ n` | 12 | 0,166516 % |
| **`|D| > n` : robuste sous un échange à marges fixes** | **15** | **0,021162 %** |

Le minimum strict est réalisable : `(0,2;3,0)` a (D=-6, n=5), puis `(6,2;3,4)` a (D=18,n=15). Une transition vers le positif ne peut pas être accélérée par des ajouts hors diagonale : ils augmentent (bc) et le seuil (n), on peut donc les écarter pour rechercher le minimum. Le décompte exact trouve **3 635 600 sur 17 179 869 184** mots quaternaires iid uniformes pour le certificat strict. Contrôle exhaustif à sept lettres et deux replays identiques.

Cela ne mesure pas anormalité ni fréquence BTC : les observations de marché ne sont pas iid uniformes. Cela justifie de mesurer la couverture et le nombre de cas TRAIN avant tout fit sur le budget de 17, sans inventer des événements lorsqu’une source manque ni remplacer la certification par la garde non stricte. Si la fermeture est trop rare, l’état en cours est une hypothèse distincte à préenregistrer. Pas de valeur de marché, score ou réserve.

[Protocole](PROTOCOL.md) · [Complément avant calcul](SUPPLEMENT.md) · [Code](fixture.js), `node fixture.js`.
