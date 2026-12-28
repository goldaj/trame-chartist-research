# Alphabet légal de la syntaxe haut/bas

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/e9cce36dcd6233904ace8a6dda6cc936cfa528df/research/glass_ceiling/20261228_envelope_parser_legal_output/PROTOCOL.md). 390 625 suites de longueur8, chacune réalisée par une enveloppe synthétique valide (largeur initiale18, incréments ±1/0), 4 687 500 contrôles de réalisation, préfixes et réflexion. Énumération directe indépendante des mots clôturés exactement à leur dernière lettre : mêmes ensembles d'émissions.

| Champ émis (sans signe cible ni âge) | DYN légal/nominal | FIXED légal/nominal |
|---|---:|---:|
| type | 25/25 | 25/25 |
| joint | 47/75 | 73/75 |
| count | 11/27 | 9/27 |
| typeLen | 73/175 | 25/25 |
| jointLen | 125/525 | 73/75 |
| countLen | 57/189 | 9/27 |

**Conclusion :** la grammaire dynamique a seulement 47/75 triples initial/final/net possibles, soit **37,33 % de la masse d'un prior uniformément nominal affectée à des états impossibles**. FIXED admet 73/75. En incluant explicitement longueur, DYN 125/525, 76,19 % impossibles. COUNT (comptes U,D plafonnés à2 et signe net) 11/27, FIXED9/27. Ces nombres ne mesurent pas la rareté empirique mais la légalité formelle. Chaque symbole peut être réalisé avec de vrais intervalles valides au sens de H≥L ; aucune conclusion de fréquence en marché.

Preuve simple : si le type initial est U, le premier D déclenche la fermeture et aucun D ne peut apparaître avant cette dernière lettre. Le nombre de U est donc ≥ celui de D et le net ne peut être négatif, même à la longueur cap8. Symétriquement initial D interdit un net positif. D'autres restrictions conjointes sont comptées exhaustivement. Pour DYN les mots effectivement fermés de longueur2 à8 sont respectivement 8, 20, 68, 260, 1028, 4100, 81925. Ce ne sont pas les fréquences uniformes des premiers événements sur mots8.

Les précédents audits de prior légal ne se transportent pas d'une grammaire à l'autre ; ce diagnostic donne l'alphabet, pas un modèle à nouveau réglage. Le signe du close et l'âge à l'origine peuvent ajouter des contraintes, non traitées ici. Aucun prix, aucun backtest ni réserve, pas de conclusion directionnelle.

[Code](run.js) · [Métriques](metrics.json), `node run.js`.
