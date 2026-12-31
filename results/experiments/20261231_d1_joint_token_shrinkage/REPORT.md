# J+1 — token conjoint et rétrécissement de dépendance

Protocole [préenregistré](PROTOCOL.md), commit a9b1c814e7dd3c8edbf19deba6d5a8f9d81c2a9a. Deux exécutions identiques octet pour octet de la sortie JSON (V8), 116 contrôles de préfixe, 18 troncatures et perturbations de la réponse courante, 54 paires à marginales et décisions égales. 72 scores exploratoires sur 6 fenêtres pré-2022, pas 72 nouvelles grammaires indépendantes. Les probabilités jointes à dépendance partielle gardent exactement les deux marginales, direction évaluée au seuil de prior fixé TRAIN+CAL. Pour l'exactitude du token, décision argmax des 10 classes ; direction marginale distincte. Bootstrap circulaire 1000 réplications blocs 30, bornes descriptives non corrigées.

1/54 bornes d'exactitude conjoint positives (JOINT roulant 2015 seulement), 6/54 bornes de gain logloss positives (2017 états gelé et online seulement) ; **0/54 les deux.** Exemple récent 2020–21 : roulant FACT 11,902 %, SHR25/50 12,859 %, JOINT 12,175 %, borne SHR25 −0,274 pp, SHR50 −0,547 pp ; logloss 2,355676 / 2,355782 / 2,367111 / 2,435501. BA direction inchangée 48,537 %, témoin LAST 57,362 %. En 2015 JOINT roulant 10,959 vs FACT 8,219 %, borne +0,274 pp, mais logloss dégrade 2,373216→2,451621. 2017 gelé logloss FACT 2,286028→JOINT 2,269701, borne +0,008306 ; exactitude 17,534→17,260. Pas de transport ni gain conjoint fiable ; ne pas choisir w sur ces fenêtres. Aucun 60 % ; réserve fermée.

## Reproduction

`node check.js <fichier pré-2022 exactement épinglé par le parent D1 amplitude>`. Voir [sortie agrégée](metrics.json), sans observations brutes ni décisions par origine.


## Correctif du départage numérique — contrôle du 31 décembre

Le contrôle multi-actifs a révélé que des sommes de probabilités mathématiquement égales peuvent produire des argmax différents à cause de l'arrondi. [Code corrigé](check_fixed.js) : première classe à moins de 1e-12 du maximum pour tous les bras, sans modifier les probabilités, le seuil directionnel ou les paramètres. [Agrégats corrigés](metrics_fixed.json), deux exécutions identiques, 7/72 scores exactitude modifiés; résultats initiaux conservés. Borne positive exacte toujours 1/54 et logloss 6/54, aucune simultanée. Exemple 2015 roulant FACT 8,219→7,945% uniquement par départage, JOINT reste 10,959%, borne maintenant +0,548pp (18R/7D), mais logloss dégrade. Fenêtre récente et conclusion inchangées. Les champs R/D des différences de logloss ne sont pas interprétables comme décomptes de réparations; utiliser uniquement leur gain et borne. Ce correctif n'est pas une nouvelle grammaire ni une nouvelle simulation comptabilisée.
