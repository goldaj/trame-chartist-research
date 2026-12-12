# VALID — Sur une minute réelle, l’horloge exchange anticipe à six coupures

Minute Bitstamp BTC/USD du 01/07/2019, mêmes messages locaux et empreinte que [H1-286](../20261207_s3r_exotic_bookstate/REPORT.md). Les deux états de carnet sont valides à **11/11** coupures. Sur **6/11**, l’horloge exchange choisit un message de plus que la réception stricte ; aucun message reçu n’est exclu par cette comparaison dans ce lot. À chacune de ces six coupures changent simultanément meilleur achat/vente (au moins un des côtés), milieu, spread, tailles du haut et état de profondeur. Les cinq autres coupures ne changent aucun des éléments testés.

Ce n’est ni une mesure de latence des auteurs Zenodo, ni une estimation de la proportion de minutes concernées : ce sont des préfixes chevauchants **d’une seule minute**. Le résultat prouve seulement que la différence de sémantique peut modifier des champs réellement observés sur Bitstamp ; l’horloge exchange seule ne doit pas servir de référence de réception. Ne republier aucun message ni niveau. Un contrôle sur le CSV indépendant complet reste distinct, non obtenu à ce stade.

Reproduction : `PYTHONPATH=. python /chemin/check.py` depuis racine de l’archive locale H1-286, code de reconstruction original importé et empreinte vérifiée. [Protocole](PROTOCOL.md). Aucun score.
