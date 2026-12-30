# Budget de bascules par cellule en H+1

**Diagnostic intéressant, pas une prévision.** Le comptage des votes positifs du menu existant (COUNT) a suffisamment de récurrences pour permettre un oracle à huit changements globaux, initialisé par les décisions CAL, supérieur à 60 % dans les deux fenêtres. Toutes les rotations de labels du même test COUNT restent en dessous de 58 %. En revanche, la partition COMPACT, malgré un meilleur plafond libre statique, n'atteint pas 60 % avec huit changements à partir des décisions CAL. L'initialisation est donc une contrainte cruciale, pas seulement la richesse du vocabulaire.

- COUNT : 1 301 / 1 315 origines sur 1 335 sous support TRAIN+CAL, 21 cellules admissibles par fenêtre. Oracle ancré 55,574 / 57,754 % au budget zéro, 58,263 / 59,737 % à quatre, **60,331 / 61,164 % à huit**. Huit changements choisis en connaissant les réponses ne sont pas huit déclenchements prévisibles. Max des quatre témoins ancrés à huit 56,995 / 57,786 %.
- COMPACT : 971 / 1 027 origines admissibles, 85 / 86 cellules. Plafond libre zéro 61,453 / 60,961 %, huit 63,270 / 62,956 % ; partant de CAL, zéro 53,058 / 53,861 %, huit 57,599 / 58,270 %. Le nombre de décisions à réparer avant même de s'adapter est trop important pour le budget. Sept rotations COMPACT sur huit franchissent aussi 60 % dans le mode libre à huit. Aucune rotation ancrée ne franchit 60 %. Quatre rotations par fenêtre ne constituent pas une preuve de significativité.

## Préenregistrement, protocole, vérification

[Protocole](PROTOCOL.md), `f53c32409ea9d0ad2b142c4357c45ef127f10f23`. Données horaires natifs et 16 SHA déjà admises 2018–2019 exclusivement ; TRAIN 4 215, CAL 4 416, deux fenêtres MONITOR 1 335. COUNT = LAST ajusté × somme des votes positifs du menu natif (pas COUNT8 de huit signes). COMPACT = LAST, COUNT8 natif, RUN, WICK-SIGN, RV-RANGE3. Support d'au moins cinq labels dans chaque classe, en TRAIN et CAL ; repli LAST sinon. Deux initialisations, gratuite avec le recul et fixée au choix équilibré de CAL. Modèle exact de coût : chacune des bascules entre deux occurrences successives de la cellule coûte un ; le premier changement est facturé en mode ancré. Programmation dynamique entière (poids de chaque classe proportionnel à l'effectif de l'autre), puis convolution max-plus des budgets entre cellules. Budget zéro vérifié contre plafonds analytiques parent. Quatre rotations 24/168/360/720 origines ; elles ne représentent pas des prédictions ou un test statistique exhaustif. Réserve fermée.

166/166 BA des parents exactes, 442 fixtures exhaustives entières dont combinaison de deux cellules, 364 contrôles de préfixe, 14 fixtures parent de plafonds, deux reprises 10,068 et 10,150 s JSON identiques SHA-256 `82fef3f58c860957b693c8d3835ad74006151cff0a6ff014ff4943a84549fb74`. 200 nouveaux plafonds diagnostiques. Reproduction : `python run.py <répertoire 2018 H1> <2018 T3> <2018 T4> <2019 H1>` (SHA contrôlés par script, ressources de données non redistribuées).

| Fenêtre | Partition | Support origines | Cellules | Oracle libre BA % (0/1/2/4/8) | Oracle ancré BA % (0/1/2/4/8) | Max rotation ancré 8 % |
|---|---|---:|---:|---|---|---:|
| 2019AugSep | COUNT | 1301/1335 | 21/30 | 56,993 / 57,493 / 58,260 / 59,298 / 61,129 | 55,574 / 56,391 / 56,997 / 58,263 / 60,331 | 56,995 |
| 2019AugSep | COMPACT | 971/1335 | 85/227 | 61,453 / 61,732 / 61,975 / 62,426 / 63,270 | 53,058 / 53,901 / 54,523 / 55,604 / 57,599 | 54,072 |
| 2019NovDec | COUNT | 1315/1335 | 21/27 | 59,582 / 60,456 / 60,921 / 61,636 / 62,642 | 57,754 / 58,324 / 58,788 / 59,737 / 61,164 | 57,786 |
| 2019NovDec | COMPACT | 1027/1335 | 86/233 | 60,961 / 61,350 / 61,589 / 62,064 / 62,956 | 53,861 / 54,892 / 55,541 / 56,606 / 58,270 | 54,518 |

Suite : préenregistrer une règle de bascule causale sur COUNT soutenu, donnant un rôle au vrai label une fois clôturé, en comparant immobilité CAL, choix retardé, rotation et LAST/COUNT8. Ne pas utiliser les dates/états optimaux de l'oracle, ni prétendre au 60 % avant une validation hors recherche. 
