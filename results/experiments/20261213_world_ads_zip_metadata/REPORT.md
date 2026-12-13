# WORLD — ADS : archive réelle joignable, format à extraire prudemment

L’[archive officielle liée ici](../20261213_world_ads_realtime_candidate/REPORT.md), annoncée à 5,1 Mo sur la page, a répondu HTTP 200 avec **172 300 363 octets**. La garde à 6,5 Mo a arrêté le transfert avant réception du contenu. Une requête de **256 Kio en fin d’objet** a ensuite renvoyé HTTP 206 avec une plage correcte ; seule la fin du ZIP a été reçue et le répertoire central inspecté. Un membre unique : `ADS_All_Vintages-zip.xlsx`, 172 300 179 octets compressés (Deflate), 207 154 448 décompressés. Les millésimes ne sont donc pas chacun un fichier extractible par position dans le ZIP externe.

La source est accessible, mais **aucune cellule ni aucun millésime n'a été lu**. Ne pas traiter la taille annoncée comme une garantie ni demander le téléchargement complet avant de savoir comment limiter la lecture. Prochain pas : lire un préfixe borné pour déterminer, à partir des en-têtes ZIP/XLSX et de la feuille d’index, si les colonnes d’époque sont identifiables. À défaut, chercher un miroir officiel daté ou programmer une extraction en flux qui saute toutes les cellules 2022–26 ; ne pas utiliser l’édition courante. L’empreinte des données antérieures à 2022 à sélectionner doit être produite avant fit.

```text
Content-Range: bytes 172038219-172300362/172300363
central directory offset 172300234; length 107; member count 1
```

Pas de réserve, score ni ordre.