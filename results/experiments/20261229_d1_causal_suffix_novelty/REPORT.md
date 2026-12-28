# Nouveauté du suffixe causal J+1

Préenregistré avant calcul ([protocole](PROTOCOL.md), commit ca8b241e3eaab69a4ee8b7bbbc83198d828e0695). Deux relectures strictement identiques, 48 bras/fenêtres distincts, 1 024 fixtures et 10 240 préfixes, 972 discordances finales NOVEL/BAG. Aucun fit sur DEV, réserve 2022–2026 fermée.

| DEV | TRAIN | N | LAST | COUNT8 | NOVEL | REVERSE | BAG | JOINT | LAG | GAP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 1022 | 365 | 44,059 % | 54,607 % | 48,896 % | 47,183 % | 44,325 % | 49,178 % | 47,187 % | 49,162 % |
| 2016 | 1387 | 366 | 46,932 % | 55,256 % | 51,621 % | 50,760 % | 49,908 % | 51,868 % | 51,850 % | 52,189 % |
| 2017 | 1753 | 365 | 46,597 % | 49,180 % | 47,319 % | 52,527 % | 47,297 % | 47,089 % | 44,649 % | 47,764 % |
| 2018 | 2118 | 365 | 44,368 % | 50,620 % | 48,917 % | 43,331 % | 44,648 % | 49,455 % | 52,185 % | 49,186 % |
| 2019 | 2483 | 365 | 51,005 % | 50,506 % | 50,059 % | 50,556 % | 51,271 % | 50,059 % | 53,466 % | 49,793 % |
| 2020–2021 | 2848 | 731 | 57,362 % | 51,966 % | 52,248 % | 47,020 % | 56,761 % | 51,947 % | 54,628 % | 53,054 % |

## Conclusion

- NOVEL est réellement distinct : sur 731 jours récents, longueur exacte vs inversée différente 387 fois, vs histogramme 551, vs retard 542. Le contenu d'ordre n'est pas un alias de l'histogramme.
- NOVEL atteint 51,621 % en 2016, borne +1,497 pp vs LAST, mais −7,928 vs COUNT8. GAP 52,189 % borne +1,822 pp vs LAST, −7,494 vs COUNT8. En 2018 LAG 52,185 % dépasse LAST (borne +3,341) mais pas COUNT8 (−2,012). Le signal retardé ne justifie pas une nouveauté fraîche.
- En 2020–2021 NOVEL 52,248 % contre LAST 57,362 %, 153 réparations/190 nuisances, borne −8,570 pp ; BAG 56,761 %, LAG 54,628 %, JOINT 51,947 %. NOVEL bat REVERSE descriptivement (borne +1,358 pp) mais perd contre BAG et LAG ; GAP perd contre LAST. Pas de transport ni de gain causal attribuable à l'ordre. Le support JOINT n'occupe que 30/162 cellules nominales sur ce TRAIN, avec 2 origines DEV non vues ; ne pas confondre cette pénalité de lissage et valeur du mécanisme.
- Les suffixes peuvent se chevaucher et les horizons sont dépendants. Les bornes sont descriptives, aucun seuil 60 % confirmé ; LAST/COUNT8 ne sont pas CUT/TWIN sur support apparié. Ne pas retoucher les huit bras sur ces fenêtres.

[Code](run.js) · [Agrégats](metrics.json). Aucun prix, prévision par date ni modèle sérialisé.
