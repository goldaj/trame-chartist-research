# D1-542 PPIWAITMASK — fenêtre causale PPI reçu, G.17 du mois non reçu

[Protocole](PROTOCOL.md) · [Mesures agrégées](metrics.json) · [Outil et production du détail par édition](../../../research/token_grammar/ppiwaitmask_d1.py)

La fenêtre commence à la première origine admissible du PPI ; elle se ferme quand le G.17 correspondant devient admissible. L'état conserve une ancienne édition G.17 déjà reçue, distincte du G.17 courant inconnu. Sa date future réelle ne figure pas dans le token. Le test synthétique retarde et modifie cette annonce : les états observés avant restent identiques. La première édition PPI est exclue du décompte d'ajustement pour réserver un PPI antérieur au témoin.

| Fenêtre | Origines au calendrier | Maximum après seuils TRAIN | Éditions et années testables |
|---|---:|---:|---|
| H1 entière | 3 130 | 1 530 h | 19 en 2020–21 |
| H1 cap 24 h | 771 | 24 h | 1 en 2021 |
| J+1 entière | 129 | 35 j | 9 en 2021 |
| J+1 cap 2 j | 60 | 0 j | 0 |

À H1, ajouter une heure de garde reporte les entrées et sorties d'une heure mais laisse les totaux de couverture identiques sur ce calendrier. Les plafonds ne garantissent pas la couverture des bougies. Aucun cas admissible n'est marqué simultané avec l'une des douze éditions chômage 2019 déjà vérifiées, mais **le calendrier des coannonces n'est pas exhaustif**. Bilan : le pilote bref prévu a trop peu de support aux deux horizons ; la fenêtre H1 entière offre une hypothèse séparée, à préenregistrer sans abaisser les seuils et avec le vrai historique de bougies. Rien ne valide l'un ou l'autre.

Commande de replay : `PYTHONPATH=$PWD:$PWD/research/token_grammar python research/token_grammar/ppiwaitmask_d1.py`. Deux sorties complètes exactes, hash dans les mesures. Aucun prix, modèle ni accès réserve.
