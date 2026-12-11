# VALID · équilibre des comptes et conflit stationnaire

Pour le chemin d’états, « sorties − entrées » est exactement l’indicatrice du premier état moins celle du dernier. Le lissage de +1 est équilibré. Quand les deux extrémités coïncident, la loi stationnaire normalisée est donc proportionnelle aux entrées : les leaders, y compris les ex æquo, ne peuvent diverger. Reboucler par une transition dernier→premier annule toujours la divergence, mais ne constitue pas un témoin à matrice fixe.

Vérifié aux longueurs 2–9, **29 520 mots**. Aucun conflit strict avant 8 ; 6 sur 6 561 à longueur 8, 24 sur 19 683 à longueur 9. Tous satisfont déjà l’accord précédent, sans conflit précédent dans leur propre mot. Pour cette fenêtre fixe, le filtre d’accord antérieur ne change donc pas la première coupe (18 + 24 sur les mots de longueur 9). Cohérent avec les [68 coupes H+1](../20261211_s3r_exotic_stationary_leader_split/REPORT.md) et les [6 J+1](../20261211_s3r_d1_stationary_leader_split/REPORT.md) identiques en couverture avec ce filtre retiré.

Nouveau filtre non justifié avant changement d’alphabet/longueur. Aucun nouvel ajustement, aucun nouveau score et aucun nouvel identifiant de grammaire. Deux rejeux identiques : `node research/trame_parallel/valid_stationary_closed_balance.js`.
