# VALID · Trois découpages trop rares pour atteindre 60 % en ne corrigeant que leurs clôtures

Avec le repère inchangé sur toutes les autres dates, on donne à chaque grammaire l’avantage irréalisable de corriger **toutes** les erreurs du repère sur ses mots fermés et de n’en introduire aucune. Ce plafond rétrospectif est exact pour ce support et cette règle de repli, pas une prévision, ni un plafond universel.

| Grammaire | Fermetures | Précision équilibrée si parfait à chaque fermeture | Corrections supplémentaires minimales hors fermeture pour 60 % |
|---|---:|---:|---:|
| FORMCUBE H+1 | 464 / 43 800 | 56,161 % | 1 635 |
| BITGAIN H+1 | 4 194 / 43 800 | 59,870 % | 56 |
| CHORDTRI J+1 | 45 / 1 826 | 55,716 % | 73 |
| WICKSHIELD J+1 | 314 / 1 826 | 62,225 % | 0 |

La dernière ligne n’est pas un gain observé : WICKSHIELD a réellement obtenu 54,029 %. Elle dit seulement que sa couverture n’excluait pas le seuil a priori. Dans les trois autres cas, **un modèle plus gros ne suffit pas** s’il n’a le droit d’intervenir qu’aux mêmes clôtures. Pour garder ces frontières strictes, mieux vaut tester un signal disponible dans les fragments ouverts, ou faire porter la décision sur un état qui conserve le dernier mot avec son âge et une règle explicite d’expiration. Ne jamais utiliser leur durée future ni remplacer les scores publiés.

Les masques ont retrouvé exactement les décomptes publiés et les probabilités gelées sont inchangées hors clôture. Deux relectures identiques, labels 2017–21 seulement, aucun fit, réserve fermée. Rejouer les quatre expériences selon leurs rapports, conserver les archives privées dans les chemins épinglés, puis lancer `PYTHONPATH=. python research/trame_parallel/valid_sparse_ceiling.py`.
