# GRAM · Le neutre observé n’est pas une lettre manquante

[Protocole avant analyse](PROTOCOL.md) · [Code](check.mjs) : `node check.mjs`. 1 024 mots synthétiques de cinq lettres, dont 781 avec au moins une valeur manquante. Propagation de l'ensemble (dernier signe, nombre de fermetures) vérifiée par énumération indépendante sur 6 144 préfixes.

- Au moins une fermeture certaine : **570/1 024** ; fermeture impossible : **68** ; indéterminée : **386**.
- L'état terminal complet est certain dans **329** cas. L’imputation neutre traite les **386 ambiguïtés** comme des absences certaines, pas comme des fermetures certaines.
- Exemple `? + 0 0 0` : si la première lettre était négative, le plus ferme ; si elle était neutre ou positive, aucune fermeture. Remplacer `?` par 0 fabrique un verdict absent. Une fermeture certaine sur un préfixe reste certaine après ajout de lettres.

Cet automate ne prétend pas inférer les valeurs manquantes. Il propose trois états portables pour trous de marché ou jointures : vrai, faux et inconnu, au même nombre de cases. Un vrai zéro observé n'est pas réinterprété comme trou. Le test ne mesure ni fréquence de marché ni gain de prédiction. Aucune réserve.