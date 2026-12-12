# Un témoin trop bien apparié peut créer 65,625 % à partir du hasard

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). 4 096 mots équiprobables de longueur 12 ; cible = signe 7, indépendant des six premiers signes. On ne compare pas des modèles BTC : l'exactitude descriptive est le maximum du meilleur décodeur par groupe (préfixe, frontières observables).

| Frontières transmises au décodeur | Préfixes avec signatures différentes selon leur suite | Exactitude descriptive |
|---|---:|---:|
| Fenêtre fixe, budget décidé avant le mot | 0/64 | 50,000 % |
| Coupure au changement, émise à réception | 0/64 | 50,000 % |
| Fenêtre fixée à partir du compte final | **64/64** | **65,625 %** |

Exemple : six premiers signes +, puis six autres + → un seul segment final et aucune coupure vue à l'origine. Même préfixe, puis alternance → sept segments et trois coupures artificiellement visibles aux positions 2, 4 et 6. Le parseur causal donne la même suite de frontières déjà émises (vide) dans les deux cas. Avec égalité des contenus passés, les futures frontières du mauvais témoin encodent déjà la réponse.

**Conséquence de méthode :** ne pas apparier par origine sur le nombre ou la durée des segments finaux après l'instant de décision. Apprendre un budget ou une distribution de durées sur des fenêtres TRAIN résolues, l'appliquer à l'avance, conserver le segment censuré et **mesurer** l'écart de budget. Tester la mutation du futur sur la date d'émission des tokens et celle des témoins, pas seulement sur les champs. Un appariement exact est possible si calculé à l'origine sur des fragments **déjà clos**, sans antidater leurs émissions. Ce contre-exemple synthétique n'identifie aucun ancien score TRAME fautif. Rejouer `python check.py`, aucun accès réservé ni donnée BTC.