# H+1 — Le retour dans une plage passée ne corrige pas CUT

| Précision équilibrée | 2018–19 | 2020–21 |
|---|---:|---:|
| CUT | **57,27 %** | **55,31 %** |
| Comptes des états sans ordre | 57,00 % | 55,02 % |
| Comptes et horloge sur une rotation | 56,86 % | 54,95 % |
| Comptes et horloge des retours réels | 56,63 % | 54,89 % |

Sur les mêmes 17 520 heures par lot, le codage des transitions, de la durée du séjour et de la récence du retour ne délivre pas de gain directionnel. Sur 2020–21, il perd 0,42 point face à CUT (IC [−0,74 ; −0,13]) avec 856 décisions modifiées. Le Brier est plus faible au sens de meilleure qualité pour CUT. L'écart entre chronologie réelle et fenêtre tournée est petit et incertain sur les deux lots. Rien n'étaye le choix de l’horloge des retours réels.

Horodatages exacts, fixture de mots à comptes identiques et préfixe invariant sous modification du futur. Les entrées étaient strictement avant l’origine ; pas de réserve. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
