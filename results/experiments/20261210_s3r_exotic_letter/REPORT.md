# H1-1018 · Lettre récupérable

Le token se ferme dès que son résumé (histogramme, moment signé et nombre de changements) détermine sa troisième lettre sans forcer le mot entier. La règle est causale ; la lettre est déjà observable au moment du token, et sa « récupération » ne mesure pas une prédiction future. Le contrôle exhaustif sur 6 561 mots vérifie que la valeur décodée est bien unique et que prolonger un préfixe ne déplace pas sa première coupe.

| Règle | Coupes / 43 800 | Précision équilibrée, TRAIN long | TRAIN court |
|---|---:|---:|---:|
| CUT | — | 55,714 % | 55,714 % |
| Sélective | 10 734 | 55,675 % | 55,675 % |
| Inclusive (mot entier permis) | 38 569 | 55,721 % | 55,644 % |
| Sans transitions | 6 403 | 55,726 % | 55,673 % |
| Même masque et durée, lettre remplacée | 10 734 | 55,682 % | 55,660 % |
| Même masque et durée, sans lecture du préfixe | 10 734 | 55,677 % | 55,667 % |
| Lettre brute sans coupe | 0 | 55,673 % | 55,667 % |
| Marginales sans coupe | 0 | 55,702 % | 55,617 % |

Écart sélectif–CUT : −0,039 point, IC95 % apparié mensuel [−0,132 ; +0,051]. Sur le même masque et la même durée la lettre décodée ne bat pas le remplacement (−0,007 point). Réussir à reconstruire plus de lettres (de 24,5 à 88,1 % des origines) ne donne pas un meilleur signal directionnel robuste : le petit excédent du bras inclusif sous l'entraînement long disparaît sous le court. Garder le résultat négatif ; seuil non atteint, réserve 2022–26 fermée.

Rejouer depuis le même corpus épinglé (SHA-256 dans les métriques et protocole) : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/letter_h1_1018.py /tmp/trame-h1-1018`. Deux rejeux, métriques identiques et toutes les prévisions locales égales ; aucune sortie par cas publiée.
