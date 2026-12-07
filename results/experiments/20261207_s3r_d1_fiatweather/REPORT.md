# D1-210 — FIATWEATHER : deux mesures de la force du dollar ne battent pas TWIN

Les variations de cinq séances de l'indice Fed et de l'inverse d'EUR/USD deviennent deux champs et deux interactions. Jointure sur 740 dates communes, D+10 conventionnel ; ce n'est pas une décomposition de l'indice Fed. La couverture des sources ne permet pas de confirmer leur millésime historique exact.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN gelé | 54,5206 % | 0,247736 | — |
| FIATWEATHER | 53,0714 % | 0,247934 | 106 |
| Sans interactions | 53,7662 % | 0,247956 | 68 |
| EUR décalé de cinq séances | 53,0802 % | 0,247920 | 104 |

−1,449 point vs TWIN, IC95 % apparié [−2,563 ; −0,443] ; 8/31 mois devant TWIN. Aucun gain du mélange de sources. Les 1 826 dates cibles et le seuil restent communs ; 1063 admissibles, 945 ajustées, TWIN exact ailleurs.

Fixtures de calendrier, échelle, horaire et masquage des labels ; double calcul identique en cache. Protocole `188d682d000b2bf5c337aef6d6216fba5dc40d59`. Code `research/s3r_d1/fiatweather_d1_210.py` ; `python -m research.s3r_d1.fiatweather_d1_210 --out daily210`. [Métriques et provenance](metrics.json). Réserves intactes et aucun ordre.
