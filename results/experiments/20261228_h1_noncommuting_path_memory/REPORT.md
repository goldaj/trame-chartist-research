# Transfert H+1 de la mémoire de trajet S3

[Protocole avant résultats](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 16 SHA, grille exacte, 8 740 TRAIN, deux segments 1 444 DEV. 6 561 mots/52 488 préfixes; parité complète JS/Python : 77 groupes histogramme+longueur OCC ambigu, 31 parmi mots fermés, 8 paires OCC/DEPTH. Frontières S3 inchangées 1 854, dont 954 avant cap; 4/4 BA LAST/CONTENT reproduites. Deux replays identiques SHA sortie triée `c45eaec97b62cbd37f276d772f33892cb42f6aa306c29608944e9b795cbaab80`. 18 évaluations.

| DEV | LAST | AGE | CONTENT | OCC | DEPTH | RETURN | SWITCH | PARITY | OCC-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 55,058 | 55,058 | 54,372 | 55,058 | 55,058 | 54,256 | 54,229 | 55,058 | 54,934 |
| 2019NovDec | 56,932 | 56,932 | 56,190 | 56,932 | 56,932 | 57,032 | 56,526 | 56,792 | 56,867 |

**Conclusion : la richesse de contenu ne se traduit pas en diversité de décisions.** OCC et DEPTH reproduisent exactement LAST dans les deux segments malgré 18 états OCC et 12 états DEPTH au lieu des deux états LAST. AGE identique également. PARITY est exact au premier et crée deux erreurs au second. OCC-LAG diffère du code frais sur 175 et 172 origines, mais ne répare que deux décisions dans chacun (4 et 3 dégradations). RETURN de novembre–décembre atteint 57,032 % vs LAST 56,932 %, 26 réparations/24 dégradations, borne −0,527 pp ; premier segment défavorable. Aucune borne positive contre LAST; même lorsque les têtes sont plus riches que le témoin, elles n'établissent pas de signal directionnel incrémental. Ne pas retuner. Aucun accès réserve ni comparaison CUT appariée.

Rejouer `python run.py <archives 2018 S1> <2018 T3> <2018 T4> <2019 quatre mois>`. Agrégats uniquement.
