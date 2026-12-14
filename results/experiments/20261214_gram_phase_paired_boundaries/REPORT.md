# Deux phases confirment la frontière, mais jamais son signe dans cette fixture

Sur 4 096 mots, chaque parseur passe 53 248 vérifications de préfixe. L'appariement causal atteint pour chaque mot le maximum calculé hors ligne par programmation dynamique. Comme les dates des deux phases sont de parité opposée, chaque correspondance est publiée un signe après sa première fermeture.

| Découpage par phase | Mots avec frontière appariée | Frontières appariées | Votes concordants non nuls |
|---|---:|---:|---:|
| Détail dyadique | 3 900 (95,21 %) | 4 800 | **0** |
| Cadence des paires discordantes | 3 664 (89,45 %) | 5 096 | **0** |
| Blocs fixes | 4 096 (100 %) | 4 096 | **0** |

Le décalage d'un signe inverse le rôle « gauche/droite » des observations qui se recouvrent. Demander naïvement aux deux phases la même polarité peut donc annihiler la sortie directionnelle même quand des milliers de frontières s’accordent. C’est une réfutation sur cette fixture exhaustive, pas un théorème pour toutes les longueurs ni une statistique de marché. Avant un autre backtest, vérifier une orientation commune ou garder le signe comme champ propre à chaque phase ; ne pas réutiliser les mêmes dates comme observations indépendantes. Reproduction : `node fixture.cjs`. Aucun test marché.
