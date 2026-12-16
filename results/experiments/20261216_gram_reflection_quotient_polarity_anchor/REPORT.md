# GRAM — Une forme miroir commune, deux ancres de polarité non équivalentes

Sur les 729 chemins ternaires de six pas, une forme miroir normalisée partage le même mot entre une trajectoire et son inverse. On attache ou non un bit de polarité.

| Encodage | Cellules | Chemin exact | Signe du solde | Premier signe |
|---|---:|---:|---:|---:|
| Forme seule | 365 | 0,14 % | 19,34 % | 0,14 % |
| Forme + bit de premier mouvement | 729 | 100,00 % | 100,00 % | 100,00 % |
| Forme + bit de solde | 659 | 80,80 % | 100,00 % | 80,80 % |

L’ancre « premier pas non nul positif » reconstitue exactement tous les chemins et peut être émise dès que le pas survient. L’ancre « solde positif » conserve le signe du solde, mais fusionne les paires non plates de solde nul : deux formes opposées ont alors le même bit. Sur 728 chemins non plats, le signe final ne peut être scellé sans hypothèse à l'instant du premier mouvement que dans **2 cas (0,27 %)**. Le plat n’a pas d’orientation et n’est reconnu comme tel qu’à la clôture.

**Candidat à retenir :** une table de formes communes et un bit d’orientation explicite, accessible séparément au décodeur. Elle réduit le vocabulaire de la composante forme de 729 à 365, pas le nombre de combinaisons complètes avec l’ancre. N’appliquer une symétrie au modèle prédictif qu’après vérification empirique ; l’inverser ne rend pas les hausses et baisses du marché équivalentes. Résultat structurel sur fixtures, sans performance BTC.

[Protocole](PROTOCOL.md) · [Calcul](check.mjs) · [Agrégats](metrics.json).
