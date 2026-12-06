# D1-96 · CROSSCUT

**Passer de 14 à 119 champs change 30 % des décisions, sans améliorer TWIN.** Sur 1 826 clôtures, 53,71 % contre 54,52 %, soit −0,81 point (IC apparié mensuel 95 % [−3,14 ; +1,47]). Trois années devant TWIN, 549 décisions changent. La borne descriptive du gain à ensemble de différences fixé est +30,02 points ; ici, l'obstacle n'est plus le nombre de différences, mais leur qualité.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN 14 champs | 54,52 % | 0,247736 |
| 28 champs, carrés sans croisements | 51,33 % | 0,248442 |
| 119 champs, croisements à sept jours | 52,16 % | 0,248380 |
| 119 champs, croisements simultanés | 53,71 % | 0,247590 |

Les termes simultanés battent le témoin à carrés seuls (+2,37 points, borne corrigée +0,16 et quatre ans sur cinq), mais ne battent ni le seuil global du protocole ni TWIN. Rang effectif du bras principal : 117–117. La fixture XOR est séparable par produit et pas avec les carrés. Tests de jointure, mutation future, TWIN et replay bit à bit. Aucun gain promu, aucune réserve ouverte ni donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_96_CROSSCUT.md) · [Code](../../../research/s3r_d1/crosscut.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.crosscut --out daily96`. Reconstituer auparavant TWIN D1-38.
