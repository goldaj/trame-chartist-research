# H+1 — Les bords de l’heure M1 n’apportent pas de signal directionnel robuste

| Précision équilibrée | 2018–19 | 2020–21 |
|---|---:|---:|
| CUT | **57,27 %** | **55,31 %** |
| Tronc agrégé | 57,07 % | 54,93 % |
| Dix premières et dix dernières minutes | 57,02 % | 55,16 % |
| Même contenu tourné de 30 minutes | 56,92 % | 55,25 % |

17 520 heures appariées dans chacun des deux lots, aucun repli sur ces lots. Face à CUT : −0,25 puis −0,15 point, IC mensuels recouvrant zéro, Brier légèrement moins bon. L’écart bord réel vs bord déplacé change de signe (+0,09 puis −0,09). La petite avance récente sur le tronc ne résiste donc ni à ce témoin, ni à l'autre lot. Les fichiers minute sont épinglés ; aucune minute de l’heure qui précède la prévision n’a été lue comme entrée. Aucun accès à la réserve. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
