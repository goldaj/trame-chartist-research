# H1-824 · CROPCLOCK — deux prévisions agricoles vues dans leur édition d’origine

Le WASDE de l’USDA publie des projections de stocks, pas des prix de marché. Ici, les stocks de fin sont rapportés à l’usage total US de la **même campagne agricole**. On a repris le maïs p. 12 et les graines de soja p. 15 de quatre PDF officiels, vérifié leurs empreintes et contrôlé que la colonne « édition précédente » du nouveau rapport reproduit exactement les stocks et l’usage de celui d’avant.

| Paire de publications | Écart | Maïs, stocks/usage | Soja, stocks/usage |
|---|---:|---:|---:|
| [584, déc. 2018](https://esmis.nal.usda.gov/sites/default/release-files/3t945q76s/4q77fw19m/kk91fq550/latest.pdf) → [585, fév. 2019](https://esmis.nal.usda.gov/sites/default/release-files/3t945q76s/nz806541q/6682x9431/latest.pdf) | 59 j | 11,85 → 11,67 % | 23,25 → 22,24 % |
| [616, sept. 2021](https://esmis.nal.usda.gov/sites/default/release-files/3t945q76s/gf06h129z/g158cg441/wasde0921.pdf) → [617, oct. 2021](https://esmis.nal.usda.gov/sites/default/release-files/3t945q76s/cc08jf37b/vx022d918/wasde1021.pdf) | 32 j | 9,51 → 10,15 % | 4,22 → 7,27 % |

Les signes sont concordants dans les deux paires, mais en septembre–octobre 2021 le soja bouge presque **cinq fois** plus en points de ratio (+3,06 contre +0,64). Ce sont deux champs d’une même publication, pas deux événements indépendants. Janvier 2019 est officiellement manquant : l’édition de février l’indique en première page ; ne pas inventer une édition ni substituer rétrospectivement février à janvier.

Le [calendrier WAOB d’époque](https://esmis.nal.usda.gov/sites/default/release-files/3t945q76s/kh04fk547/k06994480/latest.pdf#page=6) corrobore les dates 2021. L’[ERS](https://www.ers.usda.gov/topics/farm-economy/commodity-outlook/usda-outlook-process) décrit midi heure de New York comme règle générale, pas comme preuve d’heure de première mise à disposition de ces PDF. En attendant mieux, le fichier d’audit donne une borne de prudence au lendemain à 00 h New York (04 h UTC en septembre/octobre, 05 h UTC en décembre/février). Avant un test horaire, établir source horodatée de lancement et vérifier d’autres éditions et campagnes, en particulier le TRAIN pré-2017. **Aucune cible BTC, aucun score, aucun ordre.**

[Protocole](PROTOCOL.md), [code de vérification](../../../research/token_grammar/cropclock_h1_824.py), [agrégats et empreintes](metrics.json). Deux extractions exactes. Fournir les quatre PDF officiels dans un répertoire local et exécuter `python research/token_grammar/cropclock_h1_824.py dossier`.
