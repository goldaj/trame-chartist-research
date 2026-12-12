# WORLD — XDR confirmé ; première colonne à longueur variable

[Archive Zenodo publique CC0](https://zenodo.org/records/10215364), 533 936 591 octets. Une plage HTTP 206 exacte 0–16 383 a suffi. En-tête R XDR **version 2**, versions empaquetées 197890 et 131840. À l’offset 14, objet VECSXP à attributs, longueur **quatre**. Son premier élément à l’offset 22 est un STRSXP sans attributs, longueur **14 008 241**. Le lecteur s’est arrêté exactement au coupe-circuit préspécifié (vecteur d’objets >256).

Selon les [spécifications R](https://cran.r-project.org/doc/manuals/R-ints.html#Serialization-Formats), ces chaînes sont sérialisées comme objets de longueur individuelle. On ne peut donc pas sauter la colonne à l’aide de son seul nombre d’éléments comme on ferait pour des doubles. Ne pas traiter 14 millions d’entrées comme des minutes distinctes, ni comme des timestamps reçus avant l’origine. L’instrument, les autres colonnes, l’horodatage et les éventuels doublons restent à qualifier. Prochain pas : vérifier bornes, types et longueur des premiers éléments par fixture et lecture limitée, puis choisir un lecteur en flux ou un téléchargement vérifié si le schéma le permet. Ne jamais exécuter un objet R reçu.

Reproduction : `python check.py`, HTTP Range (16 Kio réellement lus sur ce test). [Protocole](PROTOCOL.md). Aucun prix, aucun score.
