# Cycle 67 · CAIRN : densité des clôtures autour du prix courant

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/6d9e960f07c4dfe82061c414eab3e978e44c5a76/research/s3r_exotic/PROTOCOL_67_CAIRN.md). Pour les 24 et 72 heures antérieures, le token encode le rang du prix et combien de clôtures se trouvent à sa proximité, au-dessus ou en dessous. Les bandes sont définies relativement aux mouvements habituels de chaque fenêtre.

| Variante | Direction H1, précision équilibrée |
|---|---:|
| Constante | 50,00 % |
| ORBIT-4 + heure | 55,01 % |
| PIVOT | 55,54 % |
| CUT | **55,71 %** |
| CUT + rang global | 55,62 % |
| CAIRN frugal, 24 h et bande étroite | 55,64 % |
| CAIRN pondéré par le volume | 55,68 % |
| Densité sans pondération | 55,68 % |
| Densité avec volumes décalés | 55,63 % |

La densité pondérée ne dépasse pas clairement le rang seul, et le volume n'ajoute pas de gain par rapport à des poids égaux. Le score ponctuel est à −0,035 point de CUT (IC 95 % apparié −0,211 à +0,152). Il ne bat CUT qu'une année sur cinq. Le Brier, qui évalue les probabilités et non les décisions, est meilleur au point estimé : 0,245478 contre 0,245526 sans pondération et 0,245642 pour CUT. Le protocole ne prévoit pas de test apparié de ce gain en Brier. Ne pas retenir un avantage de la pondération pour la direction; le test préspecifié échoue.

BTC/USD Bitstamp, 43 800 origines, plis annuels 2017–21, fenêtres antérieures à l'heure courante, aucune réserve ouverte. Fixture de masses différentes, égalités, échelles et futur, lacune neutralisée; deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. [IC, Brier et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.cairn --out exotic67`

**Suite possible :** tester si la pénalisation actuelle masque certains champs d'amplitude faible. Sans changer les données de test, comparer un équilibrage d'échelle appris sur TRAIN pour WAKE, CANCEL et CAIRN, à leurs versions d'origine et à des champs de dispersion comparable sans lien temporel. Fixer la règle sur fixture avant les mesures réelles.
