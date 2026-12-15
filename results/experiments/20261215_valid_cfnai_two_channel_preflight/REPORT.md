# VALID · Sept éditions CFNAI où nouvelle variation et révision tirent en sens opposés

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Vérification des SHA-256 et des colonnes Current/Previous des [douze bulletins du producteur publiés en 2021](../20261215_world_cfnai_2021_vintage_chain/REPORT.md). La variation entre premières éditions consécutives est exactement la variation interne actuelle plus la révision du mois précédent.

- **7/12 éditions** : opposition stricte de signe ; 4 concordantes et une sans révision. Répartition des 7 : deux dans chacun des trois premiers trimestres, une au dernier. La révision opposée vaut entre **3,78 % et 86,84 %** de l’amplitude de la variation interne dans ces cas.
- **Aucun total nul et aucune inversion de signe du total** dans cette série de 12 sorties. Le token « premier zéro » issu du contrôle synthétique n’aurait rien signalé ici. L’absence de total nul ne veut pas dire absence de compensation : l’édition de juin oppose une révision de −0,33 à une variation interne positive assez forte pour que le total reste positif.
- Les sept événements sont **sept publications**, pas un nombre de journées indépendantes multiplié par propagation du dernier niveau. Cela qualifie la représentation de l’information, non sa relation au BTC, et ne suffit pas pour chercher un seuil. Il faut étendre à plusieurs régimes et figer l’horodatage avant tout test prédictif.

Rejouer les PDF et `pdftotext -layout` avec la [collecte WORLD](../20261215_world_cfnai_2021_vintage_chain/pull.py), puis `python check.py DOSSIER_PDF_TXT ../20261215_world_cfnai_2021_vintage_chain/metrics.json`. Aucun prix, modèle, résultat de marché ni accès réservé.
