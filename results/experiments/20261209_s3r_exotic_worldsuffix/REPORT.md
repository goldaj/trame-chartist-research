# H1-911 · WORLDSUFFIX

**Trois heures de contexte sur trois marchés ne prédisent pas mieux le signe suivant du bloc BTC qu’un petit contexte BTC seul.** Le test ne lit ni la cible de prévision CUT, ni le token monde entier. On compare le sous-champ de signe de la prochaine clôture, sur 8 670 transitions communes de 2021, après apprentissage de 2 800 transitions 2020.

| Décodeur (perte en bits/symbole, plus bas = mieux) | BTC/USD | ETH/BTC | PAXG/USDT |
|---|---:|---:|---:|
| Fréquences globales seules | 1,002 | 1,023 | 1,330 |
| Dernier signe propre | 1,003 | 1,022 | 1,293 |
| Trois signes propres | 1,004 | 1,023 | **1,291** |
| Dernier signe des trois marchés | 1,007 | 1,026 | 1,298 |
| Interleaver trois marchés × trois heures | **1,018** | 1,036 | 1,311 |
| Même interleaver, marchés externes retardés de 24 h | 1,015 | 1,033 | 1,313 |

Pour le BTC, le suffixe multi-marchés ajoute **0,01494 bit** face au suffixe propre (IC95 % par mois **[+0,01085 ; +0,01921]**, hausse défavorable), et l’exactitude du signe passe de **52,63 % à 51,25 %**. Le suffixe à neuf signes voit 696 contextes TRAIN et reconnaît 83,97 % des contextes d’évaluation ; le repli est imposé sur les autres. Le témoin décalé ne fait pas moins bien de manière établie sur le BTC. Pour PAXG, exploiter ses propres derniers signes aide en revanche par rapport à ses seules fréquences, sans justifier l’emballage de tous les marchés.

Ce résultat porte sur un décodeur fini et un petit panel ; il ne valide ni une compression générale du token ni une perte de direction BTC. Aucun changement de CUT ou de grammaire canonique. Tester une factorisation par blocs et limiter la fragmentation plutôt que multiplier les tuples.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/worldsuffix_h1_911.py) · [Métriques et empreintes](metrics.json). Deux répliques cohérentes. Aucun prix ou résultat individuel publié, réserve 2022–26 fermée.
