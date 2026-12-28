# Support exact de la dérive de position relative

Protocole gelé `810fa8a752796c825707c24a5ffa1f38c0780145`, 455 bougies, 207 025 paires exhaustives, 11 661 avec au moins une largeur nulle. Aucune donnée marché lue.

Avec x = position relative normalisée (zéro si largeur nulle), les deux côtés binaires sont B=1[x>0]. Si B(t)≠B(t−1), alors `1[x(t)>x(t−1)]` vaut exactement B(t) : une valeur strictement positive est au-dessus de toute valeur non positive, et inversement. Les 102 312 paires de côtés opposés vérifient cette identité. Les 104 713 paires de côtés égaux présentent les quatre couples côté/dérive : 43 811 dérives positives et 60 902 non positives. Cela ne mesure pas leur fréquence dans BTC.

Si les deux largeurs positives sont égales, le dénominateur commun s'annule : la dérive est la comparaison `2ΔC>Δ(H+L)`, sans approximation. 17 758 paires contrôlées, dont 3 172 à centre égal (dérive exactement signe de clôture), 1 604 à clôture égale (dérive exactement signe inverse du centre). Le champ ne constitue pas une source indépendante de OHLC.

Les résultats négatifs J+1 restent tels quels. Une future question devrait isoler les cas de côtés égaux sur des origines préspécifiées, sans sélectionner la cohorte historique favorable ni changer de seuil. Aucun fit, aucun score, aucun compteur de simulation supplémentaire.

[Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
