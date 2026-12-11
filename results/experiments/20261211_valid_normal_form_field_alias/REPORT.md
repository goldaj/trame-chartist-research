# VALID · Formes normales : le champ du premier désaccord est redondant

Sur **les 65 536 mots** de huit lettres autorisés par H1-1187 et D1-1087, les 33 680 clôtures ont toutes la même relation : position du premier désaccord = longueur terminale minimale − 1 (indice commençant à 1). Le champ du désaccord ne peut donc pas porter d’information additionnelle à marché identique pour cet alphabet et cette règle. Réduire une colonne peut encore bouger une tête régularisée ; ce n’est pas un gain de représentation.

L’écart entre longueurs terminales n’est pas constant : 2 658 clôtures ont un écart de 1 et 31 022 un écart nul. Par exemple, `−1,−2,1,−2` laisse `[-2,-2]` ou `[-1,-2,-1]` ; cela ne prouve pas l'indépendance de l'écart vis-à-vis des autres champs. Le constat certain est la redondance du champ de désaccord et la non-constance de l'écart. Rejeu `node research/trame_parallel/valid_normal_form_field_alias.js`. Ni nouveau fit ni score.
