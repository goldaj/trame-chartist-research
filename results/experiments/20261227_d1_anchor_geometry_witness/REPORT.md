# J+1 · Témoin géométrique de la cible d'ancre

[Protocole avant calcul](PROTOCOL.md), résultat auxiliaire antérieur connu. Six fenêtres 2015–19 et 2020/21, entraînement croissant. 30 ajustements et six règles géométriques rejouées ; aucune réserve, aucune validation intacte. Fixtures PASS, deux exécutions identiques.

| Fenêtre | GEOM A | ANCHOR_S A | ANCHOR_GEOM A | GEOM B (diagnostic) | Accord A/B | CLOSE_LAST C | CLOSE_S C |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 70.991 % | 68.298 % | 71.187 % | 49.391 % | 77.808 % | 44.059 % | 46.585 % |
| 2016 | 69.893 % | 67.901 % | 69.808 % | 48.665 % | 76.230 % | 53.068 % | 44.167 % |
| 2017 | 75.684 % | 72.253 % | 75.679 % | 55.751 % | 78.630 % | 46.597 % | 46.936 % |
| 2018 | 72.256 % | 70.925 % | 72.669 % | 49.203 % | 76.712 % | 55.632 % | 51.084 % |
| 2019 | 68.222 % | 65.395 % | 69.951 % | 46.327 % | 77.808 % | 51.005 % | 49.540 % |
| 2020–21 | 69.710 % | 65.782 % | 70.020 % | 46.669 % | 75.239 % | 57.362 % | 47.645 % |

**Conclusion importante** : le 65,782 % appris sur l'ancre est dépassé par un témoin géométrique sans apprentissage : simple signe de la clôture actuelle par rapport au centre de la bougie. GEOM fait 68,222–75,684 % sur 6 fenêtres ; ANCHOR_S est inférieur à GEOM dans toutes. ANCHOR_GEOM ne bat GEOM avec borne positive dans aucune fenêtre. Quand on demande si l'ancre suivante est au-dessus de la **clôture actuelle** (B, différente de A et diagnostic uniquement), GEOM tombe à 46,327–55,751 %, contre 69,710 % sur A en 2020/21 et 46,669 % sur B. La forte prévisibilité A semble liée au choix de référence (ancre actuelle déjà éloignée de la clôture), non à une prédiction généralisée du mouvement du prix. Ce n'est pas une preuve d'un mécanisme de marché. CLOSE_LAST 57,362 % et CLOSE_S 47,645 % en 2020/21, pas de gain sur l'objectif officiel. Cette analyse évite de confondre objectif auxiliaire facile et innovation prédictive. Ne pas promouvoir l'ancre ; aucune comparaison TWIN appariée, aucun retune.

Rejouer : extrait du CSV lignes 1–3654 LF vérifié par FNV1a64 8bc16902c74ab2e0; `node run.cjs extrait.csv > metrics.json`. [Runner](run.cjs), [agrégats](metrics.json), dont bornes et toutes confusions. Aucun prix brut, poids ou résultat individuel publié.
