# Cycle 69 · TESSERA : composer le token en lettres

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/527f81882ba80f0918ce55f9c5d5d55b261f445e/research/s3r_exotic/PROTOCOL_69_TESSERA.md). Trois lettres rendent le contexte décodable : rang des 20 dernières minutes, sens du dernier choc détecté sur 20 minutes, rang dans les 72 heures antérieures. Le modèle compare les votes propres à chaque lettre et le supplément dû à leurs paires. Le témoin préserve exactement les marges par classe dans TRAIN, mais défait les associations de lettres.

| Variante | Direction H1, précision équilibrée |
|---|---:|
| Constante | 50,00 % |
| ORBIT-4 + heure | 55,01 % |
| PIVOT | 55,54 % |
| CUT | **55,71 %** |
| CUT + votes marginaux | 55,44 % |
| CUT + interactions seules | 55,67 % |
| TESSERA, marges et interactions | 55,48 % |
| Paires réassociées en TRAIN | 55,45 % |

Les interactions récupèrent une partie de la baisse des votes marginaux, mais l’assemblage complet ne dépasse pas CUT et ne bat pas de façon établie les paires réassociées. Delta de TESSERA contre CUT : −0,232 point (IC apparié 95 % −0,479 à +0,025); Brier 0,246102. On observe 27 états sur 64 dans chaque TRAIN et 19 à 21 par année de test. Le résultat ne signifie pas que les lettres sont dépourvues d’information : deux des trois champs sous-jacents sont déjà présents dans CUT et peuvent être comptés deux fois par le décodage. Le critère préspecifié échoue.

BTC/USD Bitstamp, 43 800 origines, cinq plis annuels 2017–21; aucune réserve ouverte. Fixture XOR, contrôle des marges, états absents lissés, bords des classes et causalité; deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. [IC, Brier et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.tessera --out exotic69`

**Suite possible :** tester une grammaire de sortie qui apprend un événement conjoint « direction à l’heure suivante et maintien/inversion ensuite ». Redistribuer les mêmes probabilités sur la direction H1 et garder chaque origine, en comparant un découpage sans sens chronologique de même taille. Aucun label postérieur n’est utilisé au moment de la prédiction.
