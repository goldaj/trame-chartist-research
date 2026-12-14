# WEI : 45 inversions de signe sur 80 comparaisons lorsqu’on mélange les maturités de publication

**175 millésimes avant 2022 récupérés et vérifiés** : 75 en 2020, 100 en 2021, 90 samedis distincts comme dernière observation visible. Le test compare les mêmes semaines à 3 jours après leur samedi de référence. Soit on soustrait deux premières estimations archivées à âge égal, soit on prend les deux dernières lignes du millésime courant. La seconde méthode compare des estimations dont la précédente a déjà été révisée.

| Année | Comparaisons appariées | Inversions strictes | Passages depuis/vers zéro | Révisions à samedi constant |
|---|---:|---:|---:|---:|
| 2020 | 36 | 24 (66,67 %) | 0 | 37 : 28 hausses, 9 baisses |
| 2021 | 44 | 21 (47,73 %) | 2 | 48 : 24 hausses, 24 baisses |
| Total | 80 | **45 (56,25 %)** | 2 | 85 |

2020 : les 24 inversions vont toutes d’une hausse à âge égal à une baisse dans le même millésime. En 2021 les deux sens sont représentés (10 et 11). Ce résultat est cohérent avec le risque décrit par [les auteurs à la NY Fed](https://libertystreeteconomics.newyorkfed.org/2020/08/tracking-the-covid-19-economy-with-the-weekly-economic-index-wei/), pas une preuve que l’estimation de même âge reflète mieux la croissance réelle. L’archive débute plus tard que le lancement attesté et ne donne ni l’heure réelle de réception ni une cause vérifiée pour les révisions d’ampleur atypique. Les branches BTC devront distinguer à âge égal, révision du même samedi, et silence, en conservant la garde temporelle. Aucun test de marché ni réserve ouverte.

[Protocole](PROTOCOL.md) · [Collecte](fetch.py) · [Validation](check.py) · [Agrégats et empreintes](METRICS.txt). À partir du [calendrier TXT](https://alfred.stlouisfed.org/release/downloaddates?ff=txt&rid=465) : `python fetch.py CALENDRIER_TXT DOSSIER_LOCAL`, puis `python check.py DOSSIER_LOCAL CALENDRIER_TXT`. Cinq lots en lecture seule, aucune valeur source publiée.