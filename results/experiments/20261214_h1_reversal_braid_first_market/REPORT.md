# H+1 · Les retournements disjoints changent la segmentation, pas la qualité de prévision

Sur **8 760 origines 2021**, la tresse à huit variations M1 ferme **4 840** fois, contre **7 152** pour les motifs réutilisables et **6 476** pour le simple quota trois hausses/trois baisses. Présence ou temps de fermeture divergent du quota sur **2 972 heures (33,93 %)**. Ces dates recouvrent **1 369 erreurs CUT** ; un oracle sans aucun dégât atteindrait **69,442 %**, mais ce chiffre reflète uniquement une large couverture et **n'est pas une prédiction**.

Après ajustement d'une seule pente sur **8 758 origines 2020**, la tresse sous-performe sur 2021 :

| Variante | Équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| CUT | 53,807 % | 0,24822047 | — |
| Tresse disjointe | 53,749 % | 0,24824110 | 16 / 21 |
| Motifs réutilisables | 53,784 % | 0,24823577 | 12 / 14 |
| Quota | 53,636 % | 0,24829443 | 39 / 54 |

La tresse ne change que **37 décisions** et son écart à CUT a un intervalle exploratoire de **[−0,195 ; +0,078] point** par blocs jours UTC. Le goulot n'est pas le nombre de découpages différents dans ce lot, mais leur capacité à cibler une erreur au moment de décider. Rien à retenir pour un modèle final. Le signe terminal n'est lu qu'à l'origine de prévision, pas à l'instant de fermeture anticipée du token ; aucune revendication d'usage plus tôt. Sources et trous contrôlés, prédictions individuelles non publiées, réserve intacte. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
