# WORLD — ADS : un seul classeur, une seule feuille, pas de millésimes indexés par membre

La [source et son ZIP externe](../20261213_world_ads_zip_metadata/REPORT.md) acceptent aussi la plage initiale `bytes 0-262143/172300363` (HTTP 206). SHA-256 du préfixe reçu : `0f4158acc4e00e3f4f04a4cfe90f369ec558f8df0e8aa91a86250b6d905cbfd1`. Une décompression bornée (plafond 1 Mio) a livré 318 076 octets du classeur interne. Seules les métadonnées XML ont été ouvertes (`workbook.xml`, relations du classeur).

- L’index du classeur nomme une seule feuille, **Sheet1**, reliée à `xl/worksheets/sheet1.xml`.
- Le membre de feuille commence à l’offset 3 147 du ZIP interne et ses données compressées occupent 207 072 144 octets selon l’en-tête local. Les chaînes partagées ont un membre séparé. La feuille n’a pas été décompressée ni ses cellules lues, notamment aucune observation ou édition 2022–26.
- Le serveur sait isoler une plage d’octets du ZIP externe, mais cela ne donne pas une plage de colonnes à travers deux couches Deflate. L’écriture d’un parseur qui filtre les colonnes d’époque après vérification de leur index reste faisable ; elle n’est pas validée ici. Préférer une ancienne édition autonome certifiée ou un petit export indexé si disponible.

Aucun modèle ni score. Audit en lecture seule, sans modifier la taille de transfert ni appliquer un repli vers des valeurs révisées.