# BTC J+1 : ordre relatif des mèches non retenu

Sur 365 clôtures cibles 2019, **47,455 %** de balanced accuracy pour le symbole de coordination des mèches, contre **52,500 %** pour TWIN, **50,415 %** avec la seule géométrie statique et **48,884 %** pour la variante décalée de sept jours. 71 réparations et 85 erreurs introduites face à TWIN. Borne unilatérale 95 % par blocs : −9,898 pts face à TWIN, −5,772 face aux descripteurs statiques, −5,749 face au décalage. Aucun transport recommandé.

La référence native Bitstamp confirme les 1 083 labels avant calcul (718 TRAIN, 365 DEV). Les mèches sont normalisées par la hauteur de leur propre bougie. Le résultat ne généralise pas à d'autres rangs ou sources ; réserve intacte. Deux exécutions CPU monothread byte-identiques, SHA-256 agrégat `50f1ef3f51aa6c58121ce3a621d7fedda32541d49d21b129da7e364397ed4564`.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)
