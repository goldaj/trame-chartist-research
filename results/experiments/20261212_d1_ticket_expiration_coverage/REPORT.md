# D1 : priorité à l’échéance, 8 fermetures de plus sur 1 826 jours

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Précontrôle D1 UTC réussi. Horloge et 48 bougies antérieures contrôlées ; seulement les timestamps du repère D1 sont ouverts, sans lire les prédictions ni les labels. Fixture et 5 478 préfixes à 6/12/18 h vérifiés.

| Bras sur 1 826 jours | Fermetures | Jours identité différente de l’échéance | Jours horloge différente | Jours nombre différent |
|---|---:|---:|---:|---:|
| FIFO | 2 866 | 124 | 8 | 8 |
| Échéance | 2 874 | — | — | — |
| Durées inversées à positions fixes | 2 894 | 573 | 189 | 178 |

15 094 tickets et 7 078 occasions B. Le gain structurel sur FIFO est **+0,28 %** de fermetures. L’identité de la paire change **6,79 %** du temps, sous le seuil préspécifié de 10 % ; dans la plupart de ces cas les dates de fermeture restent les mêmes. **Pas de fit directionnel.** Le témoin conserve les sites des tickets et confirmations mais change quelles durées vont avec quels sites : ses 2 894 fermetures n’invalident pas l’optimalité *à tickets fixés*. Ce n’est pas un avantage prédictif.

Protocole local aux 24 heures passées, sans transport de tickets entre jours. Les conclusions ne couvrent ni un signal B indépendant (A et B sont ici deux mesures des mêmes bougies), ni d’autres paramètres. Pas de relance en changeant les seuils pour atteindre la couverture ; attendre un capteur distinct, vérifier séparément identité et horloge, puis seulement ajuster si préspécifié. Réserve fermée.
