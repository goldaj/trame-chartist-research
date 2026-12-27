# Surprise effort/résultat · Transport H+1

8 ajustements, 8696 TRAIN 2018 et 2800 TEST 2019 en deux blocs contigus de 1400 et 1400 h. 16 fichiers natifs vérifiés, pas de téléchargement, réserve fermée, fixtures PASS. Même protocole que J+1 à échelle horaire, délai t−2 pour témoin, aucune réétiquette. CUT gelé 55,308 % non apparié, ne pas interpréter le score de ce support différent comme un dépassement.

| Bras | BA | changements vs LAST | réparations/dégradations | borne Δ vs LAST (pp) |
|---|---:|---:|---:|---:|
| LAST | 55.905 % | 0 | 0/0 | 0.000 |
| A | 55.905 % | 0 | 0/0 | 0.000 |
| V | 55.905 % | 0 | 0/0 | 0.000 |
| R | 55.905 % | 0 | 0/0 | 0.000 |
| S | 55.905 % | 0 | 0/0 | 0.000 |
| AV | 55.905 % | 0 | 0/0 | 0.000 |
| S-LAG | 55.905 % | 0 | 0/0 | 0.000 |
| S-V | 55.905 % | 0 | 0/0 | 0.000 |

**Tous les huit vecteurs de décision sont identiques, pas uniquement les scores arrondis.** S change réellement : 1367/2800 origines S=1, 360/2800 discordantes avec A, 572/2800 avec ratio R, 1370/2800 avec retard. Il distingue donc des contextes mais n'ajoute pas une seule décision différente. La stabilité du dernier signe est ici suffisante pour neutraliser les raffinements, pas une preuve d'absence universelle de signal. Aucun gain transporté à H+1, ni aucun gain validé dans les deux lots J+1/monde précédents. Ne pas retuner ce menu. Le volume notionnel est un proxy, pas une mesure de carnet.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).
