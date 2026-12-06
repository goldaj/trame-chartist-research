# H1-158 · ERRORMEMORY

**Se souvenir des erreurs déjà constatées ne bat pas CUT.** Sur 43 800 origines, corriger la prévision d'après les erreurs des 1, 6 et 24 heures passées donne **55,654 % contre 55,714 %** (−0,060 point ; IC mensuel apparié 95 % [−0,188 ; +0,070]). La correction ne gagne qu'une année face à CUT. Le témoin fondé sur les mêmes erreurs, un jour plus tôt, est légèrement meilleur.

| Variante | Sur les 43 800 origines | Heures ajustables | Décisions modifiées |
|---|---:|---:|---:|
| CUT seul | 55,714 % | 55,822 % | 0 |
| Mémoire des erreurs | 55,654 % | 55,760 % | 781 |
| Erreurs un jour plus tôt | 55,696 % | 55,802 % | 249 |
| Passé du marché sans les sorties du modèle | 55,631 % | 55,736 % | 884 |

Les 43 702 origines éligibles ont 48 heures historiques exactes, 42 335 possèdent assez de données de calibration. Le Brier ponctuel descend de 0,245642 à 0,245587, mais le témoin sans erreurs du modèle descend davantage (0,245577) et aucun intervalle de gain probabiliste n'a été testé. La prédiction d’origine n’est pas entraînée de nouveau ; seul le petit correcteur est ajusté en avant par mois, étiquettes distantes de 20 h. Mutation de la cible à t et dans le futur : aucune modification des champs disponibles. Les erreurs déjà observées sont de l’information causale, pas un accès aux réserves.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_158_ERRORMEMORY.md) · [Code](../../../research/s3r_exotic/errormemory.py) · [Agrégats](metrics.json). Archive CUT vérifiée, fixtures et replay bit à bit. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.errormemory --out exotic158`. Réserves intactes et aucun résultat individuel publié.
