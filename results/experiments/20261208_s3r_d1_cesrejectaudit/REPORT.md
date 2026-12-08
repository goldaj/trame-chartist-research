# D1-565 CESREJECTAUDIT — un chiffre réellement corrigé, onze rejets à requalifier

Les **12 bulletins CES** écartés dans H1-648 n’ont pas tous le même problème :
- **Six formes non reconnues** : quatre titres emploient des millions décimaux ; un titre place le chiffre entre parenthèses après une hausse légère ; un autre commence par le chômage, puis présente la variation d’emploi sans le préfixe attendu.
- **Cinq réémissions** : deux bulletins signalent des corrections au tableau des anciens combattants (et indiquent le texte inchangé), trois aux tableaux d’enquête ménages par profession. Les notes ne décrivent pas une correction du chiffre d’emploi non agricole de l’enquête établissements. Cela ne constitue pas encore une preuve indépendante de la valeur initiale.
- **Un vrai changement du titre emploi** : le [bulletin CES du 8 mai 2020](https://www.bls.gov/news.release/archives/empsit_05082020.htm) signale le 11 mai une correction des effectifs d’avril, dont la variation totale est abaissée de 37 000. Ne pas antidater cette version corrigée.

L’audit ne promeut **aucune valeur**. Requalifier les formes avec un original d’époque avant un nouveau test ; garder le cas de mai bloqué sans première version corroborée. Répartition : deux rejets d’éditions publiées en 2019, neuf en 2020, un en 2021. Dates, liens BLS et empreintes des archives dans les [métriques](metrics.json).

[Protocole préalable](PROTOCOL.md), [audit initial](../20261208_s3r_exotic_jobflowsupport/REPORT.md), [outil](../../../research/token_grammar/cesrejectaudit_d1.py). Deux replays exacts : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.cesrejectaudit_d1` avec le cache CES. Aucun marché, modèle ni réserve.
