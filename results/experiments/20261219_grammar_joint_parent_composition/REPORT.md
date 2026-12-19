# Composition de tokens : conserver une somme par étiquette

[Protocole](PROTOCOL.md) · [Rejeu](replay.js). Deux exécutions identiques sur 304 couples parcours/masque. Sans conserver les sommes intermédiaires, le produit des alphabets ajoute des possibilités hors contrainte dans **215/304 cas** (306 ajouts cumulés). Avec le couple (étiquette ordonnée, somme), le produit filtré a **0 désaccord et 0 exclusion** de la vraie étiquette.

Exemple : {"p":[-1,-1,1,1],"m":1,"exact":["-1,1"],"naive":["-1,1","1,-1"]}. Une chaîne vide représente l’absence de pas non nul. Il faut conserver l’association entre la somme et l’étiquette, pas simplement deux ensembles disjoints de valeurs possibles.

Ce résultat valide le codage sous une contrainte additive synthétique. Il ne valide ni une compression efficace sur des prix, ni un gain de prévision, ni une source OHLC. Aucun accès à la réserve.