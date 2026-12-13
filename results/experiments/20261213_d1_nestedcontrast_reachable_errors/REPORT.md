# D1 · Erreurs accessibles sur les fermetures NESTEDCONTRAST

**Même avec un arbitre parfait, la règle de fermeture M1 ne peut pas porter TWIN à 60 % : plafond 57,750 %.** Sur 1 826 jours, ses 144 fermetures ne recouvrent que 60 erreurs de TWIN (21 non-hausses et 39 hausses). La borne sans connaître les dates était 63,061 %, soit **5,312 points** plus haut. La différence vient du masque, pas de l'ajustement du décodeur.

| Ensemble où le modèle peut corriger TWIN | Jours | Erreurs TWIN | Plafond sur toute la cohorte |
|---|---:|---:|---:|
| TWIN seul | — | — | 54,521 % |
| N'importe quels 14 votes, tous parfaits | 14 | ≤14 | 55,351 % |
| Toutes les vraies fermetures | 144 | 60 | 57,750 % |
| Même masque décalé d'un jour | 144 | 66 | 58,080 % |
| N'importe quels 144 votes, tous parfaits | 144 | ≤144 | 63,061 % |

Le témoin décalé d’un jour garde la taille mais n’est pas une preuve d’absence d’information : ce n'est qu'un témoin et il n'y a pas d'inférence statistique. Sous le même plafond descriptif, il manquerait encore au minimum **38 réparations parfaites**, toutes dans la classe non-hausse, sur des dates hors masque ; cela suppose les 60 erreurs internes toutes réparées. Conclusion : pas de nouveau décodeur cantonné à ces seules fermetures. Tester une règle structurellement différente, en vérifiant d’abord quelles erreurs supplémentaires elle rend accessibles ; documenter les faux déclenchements et ne pas traiter l'oracle comme un score.

Aucun ajustement. Mêmes t, y, probabilités et seuils par pli que la référence D1-39 ; précontrôle UTC et deux replays identiques. Le texte de D1-763 disait 1 825 jours ; ses agrégats et le rejeu strict en comptent 1 826. Réserve 2022–26 fermée. [Protocole](PROTOCOL.md) · [Dénominateur](AMENDMENT.md) · [Code](replay.py) · [Agrégats](metrics.json). Rejouer depuis la racine du checkout historique avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD:$PWD/deps:$PWD/research/token_grammar python <chemin-vers-replay.py>`.
