# D1 · Le dessin d’une publication du Brent n’améliore pas sa valeur de prévision

Sur 1 826 jours BTC Bitstamp, archive ALFRED initiale 259 éditions. Respect du deuxième minuit UTC : les dates internes d’un lot ne sont pas plusieurs occasions d’agir. **514 jours** entrent dans la fenêtre d’activation (413 effectivement ajustables après minimum TRAIN) ; les autres restent TWIN. Inverser les prix de l’intérieur tout en gardant dernier prix et calendrier donne un mot différent sur 462 de ces jours.

| Bras | Précision équilibrée | Réparées / dégradées |
|---|---:|---:|
| TWIN | 54,521 % | 0 / 0 |
| Calendrier du lot | 54,648 % | 27 / 24 |
| Calendrier + dernier prix relatif | 54,648 % | 27 / 24 |
| Forme interne observée | 54,461 % | 25 / 25 |
| Forme inversée, même dernier prix | 54,334 % | 22 / 25 |

Le calendrier seul a le même score que le dernier point, et la forme perd **0,186 point** contre ce témoin (IC95 mensuel [−0,588 ; +0,162]). Son Brier 0,247837 est moins bon que celui de TWIN 0,247736. Les 27/24 changements du témoin ne suffisent pas à établir un avantage (IC vs TWIN [−0,499 ; +0,786]). La forme interne d’un lot n’ajoute donc pas de gain directionnel mesurable dans ce montage. Aucun prix ou cas individuel diffusé, réserve fermée.

Rejouer au sein du corpus `PYTHONPATH=. python check.py chemin/DCOILBRENTEU_4.zip` en environnement CPU mono-thread. Pins, ventilation TRAIN/MONITOR et agrégats dans metrics.json. Contrôle UTC et mutation d’un lot futur réussis.
