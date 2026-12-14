# J+1 · La tresse à trois heures monte à 57,475 %, mais le gain n'est pas confirmé

Ajusté sur **363 cibles 2020**, le correcteur à une pente fait **57,475 %** de précision équilibrée contre **55,698 %** pour TWIN, sur les mêmes **365 jours 2021**. Il change 61 décisions : **34 réparées, 27 erreurs ajoutées**. Le Brier baisse de 0,249911 à 0,246353. L'intervalle de différence par blocs mensuels, **[−2,49 ; +6,12] points**, ne permet pas de confirmer le gain.

| Variante | Équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 55,698 % | 0,249911 | — |
| Tresse disjointe | 57,475 % | 0,246353 | 34 / 27 |
| Motifs réutilisables | 55,041 % | 0,249698 | 40 / 42 |
| Quota | 56,405 % | 0,246992 | 42 / 39 |

La tresse ferme **211** jours, contre 298 et 276 pour les témoins. Sur **127** jours, la frontière diffère du quota, dont **50** erreurs TWIN. Corriger idéalement ces 50 erreurs atteindrait 69,418 %, simple plafond d'accès qui n'explique pas le score effectif. La règle des blocs équivalente à la tresse n'est pas un quatrième modèle. Écarts contre témoins descriptifs. Le [pilote H+1](../20261214_h1_reversal_braid_first_market/REPORT.md) ne montre pas de gain ; les deux mesures ne sont pas indépendantes.

Geler paramètres et seuils ; prochain contrôle à budget et dates égaux contre signe terminal seul, puis répliquer prospectivement ou sur une autre année exploratoire avec apprentissage strictement antérieur et sans réutiliser 2021 pour sélectionner. Trois fixtures UTC et les précontrôles de lacune ont passé. Pas de prix ni de données par cas publiés, réserve intacte. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
