# H+1 — Le renversement de récurrence ne bat pas le témoin retardé
Même support horaire et seuil natif CUT ; le correcteur apprend après chaque clôture. Sur 8 760 cibles par an, l’état commun est disponible pour 8 712 puis 8 760 heures ; CUT est conservé ailleurs.

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Signe sans transition | 56,296 % | 54,084 % |
| Renversement vs il y a 24 h | 56,402 % | 53,697 % |
| Témoin vs il y a 48 h | 56,785 % | 53,987 % |

Le changement de signe à 24 h perd contre le témoin 48 h dans les deux lots et ne bat pas CUT. Son Brier 2021 est légèrement meilleur que CUT (0,24777 contre 0,24822), mais les intervalles des deux années incluent zéro. Réparations/dégradations : 298/333 et 667/679. Aucune récurrence avantageuse à privilégier d’après ce test.

Empreinte base, pack et mutation causale vérifiés. Rejeu sous verrou H1, un fil : `PYTHONPATH=. python check.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
