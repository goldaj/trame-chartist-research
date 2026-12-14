# VALID — audit du premier couple : mêmes probabilités, décisions différentes selon le seuil

Sur la tranche exploratoire 2019–21, les deux branches retenues sur 2017–18 obtiennent les plafonds suivants, avec CUT/TWIN offert comme troisième choix :

| Horizon | Seuil commun du repère | Seuils d'origine des deux bras | Placebo des seuils d'origine, médiane |
|---|---:|---:|---:|
| H+1 | 87,587 % | **87,197 %** | 87,496 % |
| J+1 | 84,397 % | **84,509 %** | 83,736 % |

**Point d'audit important :** les archives conservent les scores probabilistes et plusieurs seuils. Les 92,65/97,50 % du crible élargi étaient valables pour la binarisation déclarée au seuil commun, **pas** pour l'ensemble des décisions d'origine. Sur H1-720, 38 379 décisions sur 43 800 sont différentes selon le seuil. Sur 2019–21, ce bras passe de **2,48 % de votes haussiers à 89,86 %** sans devenir bon : précision équilibrée native **50,189 %**. H1-765 change 9 493 décisions, D1-681 467 et D1-635 110 sur leur cohorte complète. Même avec les seuils natifs, le couple H+1 ne dépasse pas le placebo qui conserve les marges de compétence. J+1 : petit excès nominal sur ce témoin, pas validation après le choix rétrospectif des branches.

**Provenance lue dans les codes publics :**

- [H1-765](https://github.com/goldaj/trame-chartist-research/blob/main/research/token_grammar/relaygate_h1_765.py) et [D1-681](https://github.com/goldaj/trame-chartist-research/blob/main/research/token_grammar/relaygate_d1_681.py) : relais gelé à partir de sorties internes pré-2017 ; aucune case n'a déclenché, `cross` est donc le bras rangs. Les sous-modèles sont réajustés avant chaque mois avec embargo de vingt heures/jours selon l'horizon, puis le seuil natif est `prior_relay`. C'est la cadence de mise à jour des **poids** de ces modèles, pas une contrainte sur le futur **choix** du sélecteur.
- [H1-720](https://github.com/goldaj/trame-chartist-research/blob/main/research/token_grammar/portfoliobudget_h1.py) et [D1-635](https://github.com/goldaj/trame-chartist-research/blob/main/research/token_grammar/portfoliobudget_d1.py) : choix mis sous scellé sur des sorties internes pré-2017 ; modèle retenu ajusté avant 2017 avec embargo, seuil natif `priors_frozen`. Corps/mèches pour H1-720, rangs pour D1-635. Les scores natifs individuels reproduisent ceux des rapports. Cette lecture vérifie les conventions de ces scripts, pas l'intégralité des sources amont.

Si, avec ces deux bras, on ne change qu'aux **origines où ils s'opposent** (repli ailleurs), atteindre 60 % demanderait **64,66 % à H+1 / 63,05 % à J+1** de bons choix en poids équilibré dans ces états. Le choix peut changer à chaque prévision : **aucune durée minimale entre deux choix**. Ce sont des conditions nécessaires sur les mêmes archives, pas un score obtenu ni une règle de trading.

Prochaine étape : normaliser le registre par seuils originaux **documentés**, marquer séparément les décisions à seuil uniforme, et seulement ensuite lancer un premier arbitre causal. Aucune réserve ni transaction individuelle publiée.

Reproduction : `python valid_oracle_dominant_branch_provenance.py ../20261214_valid_oracle_first_frozen_pool/registry.json` avec le lecteur de l'expérience de [menu compact](../20261214_valid_oracle_compact_menu/REPORT.md). Les quatre blobs de code ont été lus : `2f28137f6`, `e6d37a952`, `9da2daf11`, `359dc8247` respectivement.
