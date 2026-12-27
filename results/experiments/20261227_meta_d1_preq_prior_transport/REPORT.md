# Actualisation causale du prior de classe — transport J+1

**Diagnostic instructif : le mauvais score CTW en ligne vient en grande partie du seuil de classe figé sur ce lot, mais sa correction n'apporte aucune décision nouvelle au témoin simple.** La version CTW-ROOT actualise la prévalence via le nœud marginal de l'arbre, avant observation suivante ; elle reproduit LAST-FIX exactement sur 5/6 fenêtres, y compris les 731 dates 2020/21. La dégradation préquentielle 49,599 % → 57,362 % disparaît sans changer la probabilité issue de CTW-ONLINE. Ce n'est pas un gain par rapport à LAST, ni une promotion.

| Fenêtre | LAST-FIX | CTW-FIX | CTW-ROOT | CTW-EWMA | CTW-LAG | KT1-ROOT |
|---|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 % | 49.435 % | 46.401 % | 48.385 % | 49.890 % | 46.401 % |
| 2016 | 53.068 % | 51.896 % | 53.068 % | 47.894 % | 54.332 % | 53.068 % |
| 2017 | 46.597 % | 49.770 % | 46.597 % | 51.168 % | 51.286 % | 46.597 % |
| 2018 | 55.632 % | 49.473 % | 55.632 % | 50.796 % | 46.468 % | 55.632 % |
| 2019 | 51.005 % | 52.104 % | 51.005 % | 45.455 % | 55.276 % | 51.005 % |
| 2020–21 | 57.362 % | 49.599 % | 57.362 % | 50.431 % | 53.642 % | 57.362 % |

**Conclusion.** Sur 2020/21 CTW-ROOT gagne +7,763 pp face à CTW-FIX (borne +4,295 pp) mais 0 pp, 0 changement face à LAST. KT1-ROOT est lui aussi exactement LAST sur 2016,17,18,19 et 2020/21. C'est un cas d'invariance de décision : actualiser simultanément le modèle et la référence de classe permet de ne pas confondre déplacement de la prévalence et nouveau signal. CTW-ROOT 2015 46,401 %, borne négative vs LAST ; EWMA a un résultat descriptif positif face à LAST en 2017 (51,168 % vs 46,597 %, borne +0,998), mais seuil retardé LAG 51,286 %, et autres fenêtres non confirmées. Aucun mécanisme causal stable au-delà du témoin simple. Les quatre scores comparés utilisent exactement les mêmes probabilités CTW online et ne changent que le seuil connu à l'origine. Ce diagnostic ne prouve pas une correction universelle ni une meilleure calibration ; ne pas optimiser le seuil ou la demi-vie sur MONITOR.

Protocole avant fit `098f1b814951fcd362ae48daaaac7dfd0ce73643`. Deux sorties identiques en 6,63 s cumulées V8. 36 bras/replays (six fenêtres, six règles), pas indépendants. FNV source, grille UTC, split, probabilité de CTW, état avant update et reproduction des scores 2020/21 PASS. Reproduction : node runner.js <CSV strictement lignes 1–3654 LF final>. TWIN historique non apparié. Aucun objectif 60% confirmé, aucune réserve, aucun conseil financier.
