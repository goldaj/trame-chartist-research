# H1-504 PAYHOURSWIDE — 56 communiqués qualifiés pour comparer salaire et heures

L'audit étend [PAYHOURS](../20261208_s3r_d1_payhours/REPORT.md) aux 60 éditions BLS de janvier 2017 à décembre 2021 dans l'archive WORKPRINT. **56 sur 60** ont des valeurs et variations explicites pour le salaire horaire moyen et la durée hebdomadaire des salariés du privé non agricole. Les cinq éditions de décembre déjà qualifiées concordent. Les quatre exclusions concernent uniquement les formulations de salaire qui n'ont pas correspondu au parseur ; elles ne sont pas assimilées à zéro.

- Salaire et heures de sens opposé dans **15 éditions sur 56**.
- Signe du produit hebdomadaire opposé au signe du salaire horaire dans **11 éditions sur 56 (19,64 %)**.
- Embargo déclaré à **12 h 30 UTC** dans 39 préfixes et **13 h 30 UTC** dans 21, à partir de l'heure New York imprimée. Aucun horodatage de réception n'est inféré.
- Deux mentions de correction : [6 déc. 2019](https://www.bls.gov/news.release/archives/empsit_12062019.htm) et [10 janv. 2020](https://www.bls.gov/news.release/archives/empsit_01102020.htm). Le tableau de résultats distingue lecture possible et certification de première version, qui reste à faire.

Le produit est une approximation à partir des chiffres arrondis par salarié, pas la masse de paie agrégée. Il y a assez de divergences pour garder les deux mesures séparées lors d'un test futur. **Aucune jointure BTC, aucun modèle ajusté**. Le premier lancement a détecté des caractères hors UTF-8 ; neuf préfixes ont été décodés en Windows-1252 avec les mêmes motifs. Deux agrégats identiques à l'octet ensuite.

[Protocole](PROTOCOL.md), [statistiques, exclusions et empreintes](metrics.json), [code](../../../research/token_grammar/payhourswide_h1.py). Tests : montant en dollars, durée stable explicitement, et formulation imprécise exclue. Réserve fermée.

```sh
python research/token_grammar/payhourswide_h1.py exotic504/a
```
