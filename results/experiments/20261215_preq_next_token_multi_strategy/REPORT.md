# TRAME · Le prochain token : prévoir, noter, puis apprendre

La demande est une **évaluation préquentielle** : à chaque origine, prévoir un seul token ; enregistrer la prévision ; comparer à la vérité à la clôture ; intégrer la vérité pour une prévision ultérieure. On ne prédit pas une chaîne à partir de ses propres erreurs. Ce protocole est pertinent pour une utilisation en direct, mais n’améliore pas automatiquement le modèle : l’évaluation de chaque prévision reste hors de son apprentissage, sans que la période entière soit un lot figé.

## Six stratégies rejouées sur les mêmes origines 2020–2021

Précision équilibrée en pourcentage. « Fenêtre glissante » remplace la plus vieille observation TRAIN après chaque nouveau résultat ; « cumul » garde tout ; contexte, vocabulaire, normalisation et ajustement du seuil sont les mêmes. Les références locales sont **55,308 % H+1** et **56,317 % J+1**, et ne remplacent pas les seuils et références globaux de TRAME.

| Horizon et stratégie | Figé avant 2020 | Cumul après chaque clôture | Fenêtre glissante |
|---|---:|---:|---:|
| H+1, récurrence entre deux journées | 55,158 | 55,199 | 55,210 |
| H+1, forme par rapport à la corde | 55,159 | 55,175 | 55,260 |
| H+1, frontière par mouvement | 55,032 | 55,158 | 55,249 |
| J+1, tronc prix/amplitude/volume | 57,895 | 55,312 | 56,063 |
| J+1, relations d’intervalles | 56,967 | 56,967 | 54,935 |
| J+1, volume signé | 57,650 | 57,144 | 56,467 |

**H+1 : petit signal sur une famille, pas sur CUT.** Sur 17 520 heures, la frontière par mouvement gagne +0,126 point en cumul (69 nouvelles corrections, 47 nouvelles dégradations ; IC mensuel apparié [+0,039 ; +0,217]) et +0,216 point en glissant. Ces gains exploratoires ne dépassent pas la référence CUT, et le sens des écarts est plus solide en 2021 qu’en 2020. Les deux autres familles ont des IC appariés qui incluent zéro contre leur version figée. L’heure de garde supplémentaire ne change pas le verdict.

**J+1 : effet opposé selon la période et la représentation.** Sur 731 jours, le tronc cumulatif perd 2,58 points (six corrections ajoutées, 25 bonnes prévisions perdues ; IC [−3,849 ; −1,314]). En 2020, les trois stratégies dépassant ponctuellement 60 % en version figée descendent entre 58,35 et 58,91 % en cumul. En 2021, les intervalles (53,55 → 54,88) et le volume signé (54,85 → 55,40) s’améliorent par rapport au même modèle figé, mais restent sous TWIN 55,70. Même le décalage d’un jour (volume signé 55,68 % en 2021) ne crée aucun gain démontré. On emploie bien les mêmes coefficients initiaux pour les deux années ; cela diffère volontairement des anciens replays qui réentraînent au changement d’année.

## Un vrai token à quatre états, plutôt que le sens seul

Définition : baisse/hausse selon la cible native, croisée avec amplitude close-à-close au-dessus ou non de la médiane TRAIN. Puis table conditionnelle selon le dernier token réellement clos. H+1 : **30,120 %** de tokens exacts en figé et en cumul ; J+1 : **30,233 %** dans les deux cas. Le cumul **abaisse** la perte logarithmique (H+1 1,3793 → 1,3770 ; J+1 1,3865 → 1,3823), donc les probabilités s’améliorent un peu sans modifier le premier choix. La fenêtre glissante ne confirme même pas ce gain probabiliste. La table de quatre états est un premier décodeur symbolique, pas une mesure de toutes les grammaires ni le seuil directionnel de 60 %.

## Décision de recherche

Adopter **prévoir → noter → apprendre** comme piste de validation réaliste à comparer à un témoin figé, **pas** comme réglage généralisé ni preuve d’amélioration. Ici le cumul améliore parfois les probabilités, mais ne relève pas le plafond directionnel. La suite utile est de tester un mécanisme d’oubli différent ou un autre décodeur avec plusieurs stratégies et un vrai test de réaction aux chocs, sans reprendre les mêmes années pour choisir des paramètres à l’infini. Ces IC sont par contraste, non ajustés sur les essais multiples.

[Protocole](PROTOCOL.md), [code de replay](check.py), [métriques](metrics.json). Contrôle des paramètres par recalcul batch à trois instants, et fixture perturbant un label : aucune prévision déjà faite n’en dépend. Avec les entrées gelées, `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py`. 17 519 mises à jour effectivement réutilisables à H+1 et 730 à J+1 ; la toute dernière réponse ne peut améliorer aucune prévision déjà notée. Entrées historiques avant 2022 seulement, dates exactes et empreintes des bases dans le code ; réserve fermée, aucune sortie par cas.
