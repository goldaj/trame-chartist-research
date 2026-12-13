# Oracle à 82 % : sa référence sans ciblage approche déjà 81 %

Sur les mêmes 1 826 cibles quotidiennes, les deux variantes autonomes de re-franchissements divergent de TWIN sur l'union de **1 070 dates** à échelle historique. Les 120 strates mois × sens prévu tiennent fixes date et décision TWIN ; déplacer ensemble les deux drapeaux à l'intérieur d'une strate conserve chacun de leurs effectifs et leur recouvrement, mais change leur coïncidence avec les erreurs. Aucun apprentissage ou ajustement supplémentaire.

| Couple autonome | Oracle observé | Espérance exacte des rotations | Bande centrale 95 % (1 000 rotations) | Témoins ≥ observé |
|---|---:|---:|---:|---:|
| Échelle historique | 82,091 % | 81,121 % | 79,998–82,236 % | 48/1 000 |
| Échelle compensée | 80,634 % | 81,171 % | 80,067–82,219 % | 843/1 000 |

Sous rotation uniforme, un emplacement reçoit une modification de l'union avec sa fréquence dans la strate. Multiplier cette fréquence par la masse pondérée des erreurs de la strate donne exactement la contribution moyenne au plafond. La moyenne du témoin historique récupère **96,5 % de la hausse d'oracle** entre TWIN (54,521 %) et l'oracle observé. L'écart résiduel est **+0,97 point** dans le bras principal et **−0,54 point** après simple changement d'échelle. Ce n'est pas une valeur p confirmatoire : diagnostics sur la même période, rotations d'indices à l'intérieur des strates et candidats déjà examinés. Les modèles réels ne battent pas TWIN. Il ne faut ni promouvoir ce routeur ni classer les familles par plafond brut.

**Conséquence pour la recherche :** accompagner un plafond élevé d'un témoin qui garde couverture, sens et dépendance des variantes. Si l'excédent disparaît, chercher une nouvelle information explicative plutôt qu'un modèle plus cher pour exploiter des désaccords interchangeables.

[Protocole](./PROTOCOL.md), [script](./check.py), [résultats et SHA](./metrics.json). Rejeu à la racine du dépôt comme le pilote autonome ; minuit et TWIN revérifiés. Aucune réserve ni donnée par date publiée.
