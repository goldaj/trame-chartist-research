# H1-671 CUSHINGVINTAGE : la saturation physique était révisée sous le même chiffre rond

Source EIA, [archive par édition](https://www.eia.gov/petroleum/supply/weekly/archive/). Les trois classeurs sont récupérés et épinglés dans les métriques ; le libellé et la cellule sont vérifiés en recalculant stocks nets divisés par capacité opérationnelle. Le signal envisagé mesure la tension physique à Cushing par rapport au reste du bilan national, pas un prix WTI.

| Édition | Semaine | Cushing | États-Unis | Première origine H1 retenue, UTC |
|---|---|---:|---:|---|
| [8 avril 2020](https://www.eia.gov/petroleum/supply/weekly/archive/2020/2020_04_08/wpsr_2020_04_08.php) | 3 avril | ligne absente | 54,444 % | 9 avril 05 h |
| [6 mai 2020](https://www.eia.gov/petroleum/supply/weekly/archive/2020/2020_05_06/wpsr_2020_05_06.php) | 1er mai | 83,270 % | 61,928 % | 7 mai 05 h |
| [24 juin 2020](https://www.eia.gov/petroleum/supply/weekly/archive/2020/2020_06_24/wpsr_2020_06_24.php) | 19 juin | 57,538 % | 61,647 % | 25 juin 05 h |

Dans l'édition de juin, le **même 1er mai** passe de 83,270 % à 83,385 % (+0,115 point) : stocks nets 63 363 → 63 235 et capacité 76 093 → 75 835 milliers de barils. Les deux valeurs donnent 83 % à l'unité, le commentaire du [29 juin](https://www.eia.gov/TODAYinENERGY/detail.php?id=44256) ne détecte donc pas la révision. La note du classeur situe la diffusion de la nouvelle capacité au 29 mai et la première intégration au WPSR au 3 juin, avec correction des anciennes semaines. Ne jamais utiliser un tableau de juin pour remplir mai. La ligne nationale d'avril n'est pas un substitut à Cushing.

L'[article EIA d'avril](https://www.eia.gov/Todayinenergy/detail.php?id=43375) et le [PDF du 6 mai](https://www.eia.gov/petroleum/supply/weekly/archive/2020/2020_05_06/pdf/wpsrall.pdf) décrivent le calendrier habituel à 10 h 30 pour le WPSR. Ils ne constituent pas une preuve de l'heure d'accès publique de l'annexe XLSX. Les propriétés internes de modification du classeur n’en sont pas une non plus. Le gate daté ci-dessus n'est pas une reconstitution intrajournalière.

[Protocole](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/cushingvintage_h1.py). Rejeu : `python research/token_grammar/cushingvintage_h1.py DOSSIER_DES_TROIS_XLSX` (openpyxl, zoneinfo). Deux sorties exactes, tests été/hiver et ratios. Deux paires dans trois éditions, aucun ajustement sur BTC et aucun score. Suite utile : repérer la première apparition de Cushing, puis constituer une suite de premières éditions et compter les annonces indépendantes avant de choisir un pilote.
