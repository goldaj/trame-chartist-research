# H+1 · Les silences changent quelques frontières, sans battre CUT

Sur les **8 760 heures** de 2021, l'automate combiné ferme **5 226** fenêtres ; mouvements seuls **4 994**, silences seuls **127**, premier des deux témoins **5 068**. Le candidat change l'existence ou le pas de première fermeture sur **357 heures** face à ce dernier témoin : 184 fermetures exclusivement du combiné et 26 exclusivement du témoin. Ces différences touchent **172 erreurs CUT**, pour un plafond oracle **55,768 %** contre **53,807 %** sur ce lot. Ce plafond ne correspond à aucun modèle appris.

| Variante | Équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| CUT | 53,807 % | 0,24822047 | — |
| Combiné | 53,580 % | 0,24837516 | 65 / 85 |
| Mouvements seuls | 53,706 % | 0,24829503 | 35 / 44 |
| Silences seuls | 53,750 % | 0,24825313 | 4 / 9 |
| Premier des témoins | 53,489 % | 0,24838371 | 62 / 90 |

Le combiné bat le premier des témoins mais pas les deux composantes séparées ni CUT. Écart exploratoire contre CUT **[−0,503 ; +0,046] point** par blocs jours UTC. Ne pas promouvoir. Les 127 fermetures au silence seul contrastent avec sa fréquence élevée dans le nul ternaire uniforme : preuve de l'importance de la distribution des entrées.

Correcteur strictement nul hors fermeture, ajusté sur 8 758 origines 2020, sans toucher à la réserve. Un silence signifie ici deux closes consécutives égales, pas que personne n'a exécuté. Aucun résultat individuel ni prix publiés. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
