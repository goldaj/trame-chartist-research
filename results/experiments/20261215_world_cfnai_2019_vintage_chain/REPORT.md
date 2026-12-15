# WORLD · CFNAI 2019 : une révision suffit à changer le signe du signal mensuel

[Collecte](pull.py) · [Code](check.py) · [Agrégats et SHA-256](metrics.json). Réplication chronologiquement distincte du [lot 2021](../20261215_world_cfnai_2021_vintage_chain/REPORT.md), sur douze bulletins du producteur publiés en 2019. Les onze rapprochements du niveau « Previous » avec le bulletin d’avant concordent. Les couvertures attestent toutes 8 h 30 ET : huit 12 h 30 UTC, quatre 13 h 30 UTC, sans prouver la réception.

**Contre-exemple observé :** le [bulletin du 25 mars 2019](https://www.chicagofed.org/-/media/publications/cfnai/2019/cfnai-march2019-pdf.pdf#page=1) donne une variation interne de **−0,04**, mais le changement entre les deux premières observations est **+0,14**. La révision de **+0,18** de la valeur précédente explique le renversement. Dans la chaîne 2021, les deux signes des variations concordaient dans les 12 éditions, donc ce résultat 2019 ne se déduisait pas de la simple fréquence des oppositions de 2021.

- **9/12** variations internes et révisions opposées (contre 7/12 en 2021) ; pas de total nul. La règle « zéro du total » manque les neuf en 2019 et les sept en 2021. Une seule opposition suffit à inverser strictement le signe dans ce lot.
- Deux retournements de signe du **niveau précédent**, distincts de l’inversion de la **variation** : −0,15→+0,05 en [mai](https://www.chicagofed.org/-/media/publications/cfnai/2019/cfnai-may2019-pdf.pdf#page=2) et −0,02→+0,03 en [août](https://www.chicagofed.org/-/media/publications/cfnai/2019/cfnai-august2019-pdf.pdf#page=2).
- Cette source mensuelle permet de construire un token « donnée nouvelle » et un token « révision » sans antidater la correction. Douze observations nouvelles ne sont pas un échantillon de validation sur BTC ; aucune valeur n’est injectée dans une prévision dans ce contrôle.

Rejeu `python pull.py DOSSIER puis python check.py DOSSIER`. Données officielles seulement, aucune valeur de marché ni accès à la réserve.
