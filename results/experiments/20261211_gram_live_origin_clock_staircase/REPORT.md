# GRAM — Découper plus près de l’origine, pas dans la bougie à prévoir

Dans les données historiques le label t indique la clôture de la bougie à prévoir. La décision se situe à **o=t−1 h**. Beaucoup de grammaires récentes finissent leurs entrées à t−3 h, soit **deux heures avant cette décision**. La fixture montre qu’une bougie H1 qui clôture à o mais arrive 21 s plus tard ne peut entrer dans cette décision, tandis qu’une vieille clôture et des minutes déjà reçues le peuvent. Confondre l’heure d’ouverture et de clôture lit jusqu’à la bougie cible. Le reçu réel n'est pas connu dans la série historique : un tampon de **deux minutes** est un scénario de test, pas une preuve de latence du flux.

La méthode de comparaison garde le même BTC, la même cible, les mêmes origines et la même grammaire à différents points de coupure. Ajouter un témoin **signes seuls** pour que l'information fraîche et le besoin d'une nouvelle syntaxe ne soient pas confondus. H1 à clôture simultanée reste une borne idéalisée. La convention o=t−1 h et le tampon M1 ont déjà été utilisés dans [WICKCHOIR](../../../research/token_grammar/wickchoir.py) ; la nouvelle question est l'effet apparié de leur âge pour une grammaire fixée, pas l’existence de cette convention.

[Protocole](PROTOCOL.md) · [Fixture](METRICS.json) · [Code](../../../research/trame_parallel/gram_live_origin_clock_staircase.js).
