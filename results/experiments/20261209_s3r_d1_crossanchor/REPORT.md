# D1-798 · CROSSANCHOR-D1

**Un seul label sur 100 change** quand on remplace le départ Bitstamp par celui de Coinbase, à arrivée commune et prévisions gelées. Sur ces jours, l’avantage de TWIN complet par rapport à la version privée des trois dernières heures est **+3,673 points** au départ Bitstamp et **+3,446** au départ Coinbase. Différence +0,228 point (IC blocs semaines [0 ; +1,029]). En exactitude non pondérée, l’écart est +3 points dans les deux cas, donc **zéro** différence. Le changement de pondération des classes suffit à expliquer le contraste de précision équilibrée sur ce petit lot.

| Label de diagnostic | TWIN | Sans les trois dernières heures | Écart |
|---|---:|---:|---:|
| Départ Bitstamp, arrivée commune | 48,996 % | 45,323 % | +3,673 points |
| Départ Coinbase, même arrivée | 47,997 % | 44,551 % | +3,446 points |
| Départ commun, arrivée Bitstamp | 47,997 % | 44,551 % | +3,446 points |
| Même départ, arrivée Coinbase | 48,990 % | 42,828 % | +6,162 points |

Tous les scores du tableau sont sur cinq jours de chacune de vingt semaines prédéfinies ; ils ne changent pas le score TWIN de **54,521 %** sur les 1 826 jours officiels. Le témoin sans apprentissage de retournement du dernier jour a un contraste diagonal de −0,011 point de précision équilibrée et zéro en exactitude ordinaire. Le contrôle arrivée ne s’appuie que sur trois désaccords. Ces chiffres ne permettent pas d’étendre le résultat horaire H1-877 au quotidien ni de prouver son absence à J+1. Aucun ajustement, cible modifiée ni nouvelle grammaire.

[Protocole](PROTOCOL.md) prépublié (`2eb767fc66797d7c325de1a4b09b5ea0b05f733e`), [code et fixtures](../../../research/token_grammar/crossanchor_d1_798.py), [agrégats et empreintes d’entrée](metrics.json). Deux répliques identiques des agrégats (`1ad60e23ecc473d1b0c8283f3e20671a5873d246a5f2f04a1c253d0bdd42d758`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.crossanchor_d1_798 SORTIE.json`. Réserve 2022–26 fermée ; aucun ordre, aucun prix brut ni prédiction individuelle publié.
