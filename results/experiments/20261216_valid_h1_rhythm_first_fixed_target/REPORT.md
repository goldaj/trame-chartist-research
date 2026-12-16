# VALID — Le premier token rythmique ne bat ni CUT ni le ratio d’amplitude
Rejeu Bitstamp sur deux lots de **17 519 heures**, même TRAIN de 8 760 cas en 2017, battements disponibles sans exclusion d'heures. Cibles à **un pas horaire fixe**, pas à la prochaine fermeture du battement.

| Entrée en ligne | Direction 2018–19 / 2020–21 | Brier amplitude 2018–19 / 2020–21 |
|---|---:|---:|
| CUT inchangé | **57,27 % / 55,31 %** | sans objet |
| Ratio seul | 57,00 % / 55,09 % | 0,206565 / 0,205063 |
| Ratio et rythme ordonné | 57,14 % / 55,15 % | 0,207450 / 0,205761 |
| Ratio et rythme tourné d'un cran | 56,94 % / 54,98 % | 0,207430 / 0,205729 |
| Ratio et délai médian seul, par classes | 56,88 % / 55,02 % | 0,206519 / 0,204946 |

Le rythme original corrige **596 et 759** erreurs de sens mais en crée **614 et 765**. Le token d'amplitude exact fait **26,46 % et 27,48 %**, sous le ratio seul (27,26 % et 27,72 %). Les différences de Brier face au ratio seul sont défavorables sur les deux lots (intervalles par blocs au-dessus de zéro), et le témoin tourné fait légèrement mieux sur les probabilités. Ces résultats n'écartent pas d'autres rythmes, mais n'appuient ni cette combinaison de trois champs ni le choix d'un seuil après coup. Pas de réserve lue.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.py) · [Tous les bras](results.json).
