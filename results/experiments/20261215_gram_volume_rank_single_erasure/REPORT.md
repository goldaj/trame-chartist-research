# GRAM · Le contraste gros/petits volumes peut changer de signe si une bougie manque

[Protocole](PROTOCOL.md) · [Code](check.cjs) · [Agrégats](metrics.json). Six corps ordonnés par volume croissant, valeurs −1/0/+1, chaque mot complet soumis à ses six suppressions unitaires (729 mots). Après suppression les rangs sont recalculés, sans aucun remplacement externe.

| Objet | Signe non nul à l’origine | Signe inchangé dans tous les cas | Au moins un retournement strict | Au moins une neutralisation |
|---|---:|---:|---:|---:|
| Somme top 2 − somme bottom 2 | 558 | 226 | 128 | 300 |
| Somme des six corps | 588 | 336 | 0 | 252 |

Retournement et neutralisation peuvent coexister lors de suppressions différentes. Exemple `[-1,-1,+1,-1,-1,0]` : contraste +1, mais −1 si l’on retire l’un des deux premiers corps. Le témoin sans volume vaut −3 et demeure négatif. Pour le contraste, seuls quatre cas sont à tester : retirer l’un des deux rangs extrêmes de chaque côté ; supprimer un des deux rangs du milieu ne change rien. Le remplacement par le troisième plus gros ou petit du même paquet redonne la formule exacte ; les 4 374 suppressions concordent avec le recalcul.

La somme est une somme d’entiers bornés à une unité par lettre : la suppression d’une lettre ne peut la faire passer directement de + à −. Ce n’est pas vrai pour des amplitudes réelles quelconques. Le résultat ne mesure ni les incidents de données ni la précision sur le BTC : pour un éventuel essai, le certificat doit être calculé **sur des fenêtres complètes** à titre de robustesse, et comparé à couverture égale, jamais comme permission de remplir un trou. `node check.cjs`.
