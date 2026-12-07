# H1-384 BREATHCUT — transférer une coupe de volatilité à H+1 sans retouche

Appliquer strictement le découpage de [D1-303](../s3r_d1/PROTOCOL_303_BREATHCUT.md) à une fenêtre glissante de 24 rendements H1 terminant à la dernière clôture observable, pas seulement à minuit. Même trois champs, paramètres et témoins fixe/miroir. La cible devient le signe de la prochaine clôture H1, pas le prochain token ; CUT est la référence et la valeur de repli.

43 800 origines communes pré-2022 ; TRAIN cumulatif mensuel, embargo 20 heures, minimum 720, Ridge identique à MISALIGN-H1. Rapporter précision équilibrée, Brier et écarts par mois, tests existants de collision, unité, lacune et futur. Deux relectures CPU, séries et sorties par cas privées. Le transfert rétrospectif n'est pas une confirmation indépendante ; réserve fermée.
