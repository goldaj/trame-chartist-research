# TRAME · Le prochain token entier peut profiter d’un apprentissage en ligne à H+1

Deuxième passe après [six comparaisons directionnelles](../20261215_preq_next_token_multi_strategy/REPORT.md). Le décodeur donne directement une distribution sur **quatre tokens** (direction × amplitude haute/basse, médiane TRAIN), à contexte identique (dernier token reçu et champs historiques). Tous partent des mêmes coefficients pré-2020, et les bras en ligne mettent à jour *après* l’enregistrement de la prévision précédente et seulement quand la réponse est close. Les pas ne sont pas choisis d’après les résultats.

| Horizon, grammaire | Token exact figé | Pas fixe | Pas décroissant |
|---|---:|---:|---:|
| H+1, récurrence | 32,82 % | 32,61 % | 33,20 % |
| H+1, frontière par mouvement | 32,93 % | 33,24 % | **33,56 %** |
| J+1, intervalles | 29,82 % | **33,11 %** | 32,56 % |
| J+1, volume signé | 29,55 % | 29,41 % | 29,82 % |

**H+1 : le pas décroissant améliore les probabilités sur deux grammaires.** Perte logarithmique récurrence 1,33789 → 1,33187 (gain IC mensuel [+0,00210 ; +0,00983]), et frontière par mouvement 1,33704 → 1,33036 ([+0,00260 ; +0,01057]). Pour la frontière, gain en premier choix **+0,63 point** (IC [+0,07 ; +1,22], 17 520 heures). Il tient surtout à 2021 : 30,68 → 32,03 %, contre 35,18 → 35,09 % en 2020. Pour la récurrence, le premier choix recule de 0,68 point en 2020 avant de gagner 1,44 point en 2021 ; le gain réuni reste incertain (IC [−0,33 ; +1,13]). Le pas fixe ne confirme pas le gain top 1 de la frontière, et le sens des écarts dépend donc du modèle, du régime et du pas.

**J+1 : encore trop incertain.** Les intervalles à pas fixe passent de 29,82 % à 33,11 % (IC du gain [−0,55 ; +7,37] points sur 731 jours), mais le volume signé ne reproduit pas l’effet. Le gain de perte logarithmique des intervalles traverse aussi zéro, et le pas fixe est moins bien calibré en 2021. Aucun résultat n’établit un gain quotidien fiable.

**Conclusion actuelle.** Ne pas modifier le modèle TRAME directionnel en production ni changer l’objectif 60 %. Garder l’apprentissage après clôture comme **candidat H+1 pour le token exact**, où il fait mieux sur quelques critères ; exiger une réplication sur plusieurs périodes et une définition de token inchangée. À J+1, garder le contrôle figé comme comparaison obligatoire. Ces écarts et IC sont exploratoires, par contraste, sans correction sur essais multiples et sans ouvrir la réserve. Le premier choix sur quatre classes, leur perte logarithmique et la précision directionnelle ne sont pas interchangeables.

[Protocole](PROTOCOL.md), [code de replay](check.py), [métriques](metrics.json). Depuis le même dossier des entrées gelées, `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py PATH_PREMIER_CHECK` (script du [premier essai](../20261215_preq_next_token_multi_strategy/check.py), empreinte Git vérifiée). Fixture de perturbation temporelle, aucune sortie par cas ni observation de réserve.
