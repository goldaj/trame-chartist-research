# Quantile glissant des masques et transport de fréquence J+1

**Résultat négatif.** 210 évaluations dont 114/114 témoins reproduits à l'identique et 96 nouveaux tests, deux replays identiques. Quatre seuils au tiers inférieur des 365 états précédents (sans état courant), retards 7/14/28 appliqués à la décision historique de chaque quantile. LAST/COUNT8 toujours figés, pas de réapprentissage d'étiquette sur le moniteur. Réserve 2022–26 fermée.

| Période | VOL fixe (n) | VOL glissant (n) | DISP fixe (n) | DISP glissant (n) | LAST |
|---|---|---|---|---|---:|
| 2015–2015 | 48.494% (180) | 49.010% (153) | 49.010% (179) | 48.445% (152) | 44.059% |
| 2016–2016 | 48.407% (231) | 46.886% (171) | 48.727% (241) | 45.998% (168) | 46.932% |
| 2017–2017 | 46.597% (0) | 48.317% (15) | 47.073% (8) | 48.118% (21) | 46.597% |
| 2018–2018 | 55.806% (145) | 54.409% (177) | 56.096% (133) | 54.193% (168) | 55.632% |
| 2019–2019 | 47.348% (187) | 49.443% (129) | 47.880% (190) | 50.224% (132) | 48.995% |
| 2020–2021 | 56.259% (132) | 56.130% (220) | 56.133% (139) | 54.953% (204) | 57.362% |

La fréquence de VOL passe de 0 à 15/365 en 2017 (DISP 8 à 21/365) : le régime reste profondément en dehors du seuil, malgré adaptation passant par les seuls états passés. En 2020–21 VOL active 220/731 contre132/731 sans amélioration directionnelle (56,130 vs56,259 fixe et57,362 LAST). DISP active204 contre139 et baisse à54,953 vs56,133. Améliorer la couverture ne garantit donc pas la qualité du routeur.

2019 DISP-ROLL-LAG7 52,733 % vs LAST48,995, borne +0,813 pp, mais vs COUNT8 50,239 borne −3,704. Le bras sans décalage 50,224 % reste sous ce témoin. 2020–21, DOM-ROLL-LAG14 57,114 %, 38 réparations/39 dommages, borne −2,133 pp face à LAST. Le meilleur score rétrospectif des nouveaux bras reste sous le simple LAST sur le bloc récent. Aucune borne positive commune contre LAST et COUNT8 sur l'une des six fenêtres. La glace du seuil fixe n'explique donc pas à elle seule le plafond ; décalages et taux d'application doivent rester des témoins, pas des variables à optimiser sur DEV. [Préenregistrement](PREREGISTRATION.md) · [Code](run.js) · [Métriques](metrics.json). Aucun signal indépendant validé, aucune donnée brute.
