# J+1 — horloge désaccord moyenne/médiane : effet local, pas de transport

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/ae409ea3064c6465d1b446c693806c959c5568c0/results/experiments/20261228_d1_mean_median_discordance_clock/PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json)

54 évaluations, 18 026 mots synthétiques, 413 416 contrôles de préfixe, réflexion et échelle par mode/barre, 574 durées de frontières retardées identiques sur historique. L'assertion de séparation du premier alphabet a interrompu le calcul avant score : sur les mots à cinq niveaux de longueur six, le signe médian et le vote diffèrent mais la frontière stricte ne diffère pas. L'extension synthétique préenregistrée à sept niveaux sur quatre lettres fournit la distinction ; 1684 signes médiane/vote distincts et 24 mots de frontières différentes sur les deux lots. Exemple [−4,−1,+2,+2]. Aucun ajustement de fenêtre, seuil ou règle.

| DEV | LAST | AGE | LENGTH | EMIT | MED | UNIT | FIX4 | CLOCK-LAG | TOKEN-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 % | 48,030 % | 49,196 % | 52,599 % | 49,857 % | 54,278 % | 49,842 % | 53,731 % | 55,294 % |
| 2016 | 53,068 % | 50,916 % | 54,396 % | 56,960 % | 55,220 % | 52,582 % | 48,068 % | 53,077 % | 49,505 % |
| 2017 | 46,597 % | 50,852 % | 58,427 % | 51,669 % | 58,242 % | 53,005 % | 48,135 % | 56,076 % | 56,430 % |
| 2018 | 44,368 % | 51,316 % | 53,332 % | 55,310 % | 56,554 % | 52,253 % | 52,105 % | 54,040 % | 56,285 % |
| 2019 | 51,005 % | 57,836 % | 51,923 % | 50,323 % | 52,751 % | 54,563 % | 49,214 % | 52,467 % | 53,067 % |
| 2020–21 | 57,362 % | 51,120 % | 51,227 % | 56,014 % | 53,550 % | 52,680 % | 49,465 % | 51,432 % | 51,840 % |

2020–21 : 121 fermetures MED dont 68 déclenchées, UNIT 113 dont 52, FIX4 182. Les tokens MED sont distincts du fixe sur 684/731 origines, d'UNIT sur 317, du CLOCK-LAG sur 336. Malgré cela MED 53,550 % contre LAST 57,362 %, 350 décisions changées, -20 bonnes réponses nettes, borne -7,780 %. Borne positive contre FIX4 (+0,973 point) mais négative contre UNIT et CLOCK-LAG. EMIT meilleur des enrichissements sur cette période, toujours sous LAST.

2017 : MED 58,242 % contre LAST 46,597 %, +58 bonnes réponses nettes, borne +5,563 points ; contre UNIT borne +0,012 point, contre FIX4 +6,746 points, mais contre CLOCK-LAG −0,484 point. LENGTH atteint 58,427 %, sans attribution au contenu. En 2018 notamment LAST est inversé sur cette amorce (44,368 %), ce qui n'est pas une victoire absolue ni une référence appariée TWIN. En 2019 et 2020–21, l'effet ne se transporte pas.

Ne pas retuner. CSV D1 Bitstamp 2012–2021, TRAIN croissant, coupures causales après clôture, cible inchangée. `node run.js <CSV limité aux 3654 lignes>`. Aucun prix, signal individuel ni poids publié, aucun accès réserve.
