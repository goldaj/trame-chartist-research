# H1-915 · HALFPLANESEAL

Un préfixe ferme quand les vecteurs corps/mèche ne peuvent plus rentrer dans un demi-plan **même après suppression d’une bougie**. Le calcul vérifie chaque direction observée autour de l’origine. Exemple synthétique : deux orientations opposées sur chaque axe ne suffisent pas à certifier toutes les rotations ; un ensemble peut présenter des signes opposés sur chaque axe tout en restant d’un côté d’un demi-plan oblique. Le critère de deux témoins stricts de chaque côté concorde avec le retrait exhaustif sur 70 mots synthétiques et leurs préfixes.

| Découpage | Fermetures 2017–21 | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| M1, certificat robuste au retrait d’une bougie | 41 402 (94,53 %) | 55,729 % | 55,703 % |
| M5, même règle | 10 049 (22,94 %) | 55,713 % | 55,710 % |
| M1, deux signes sur les seuls axes | 41 467 | 55,689 % | 55,709 % |
| M1, certificat sans suppression | 42 772 | 55,641 % | 55,682 % |
| CUT gelé | — | 55,714 % | 55,714 % |

À la minute, le certificat robuste attend 9 minutes médianes contre 6 pour le certificat ordinaire. Le TRAIN long ajoute 7 008 fenêtres fermées, mais le bras principal reste à **−0,011 point** (IC95 % par mois **[−0,082 ; +0,063]**). Aucun gain établi face à CUT sur les mêmes 43 800 origines. Les conditions de clôture et de robustesse sont vérifiées pour les vecteurs observés, pas pour toutes les bougies futures ni comme preuve de direction.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/halfplaneseal_h1_915.py) · [Métriques et empreintes](metrics.json). Deux répliques cohérentes. Données individuelles privées, réserve 2022–26 fermée.
