# VALID — Une grille admise après confirmation avait prévu l’autre bit

Deux relectures identiques. Les 321 clôtures jusqu’à longueur 12 sont retrouvées avec leurs prolongements. Sur **65 536** mots de longueur 16, 5 798 ferment : 5 764 après un silence confirmé, **34 après une impulsion confirmée**. La restriction aux silences provenait donc de la fenêtre 7–12 ; elle n’est pas une loi générale.

Une nouvelle grille parmi les meilleures devait avoir prévu le contraire du dernier bit observé : si elle l’avait prévu correctement, sa masse et son coût auraient été admissibles au pas précédent et elle y aurait déjà été optimale. En conséquence elle était à une impulsion d’écart, et avait une erreur de moins avant l’ajout de la dernière lettre. Vérifié sur **7 892 admissions**. Dans 3 070 clôtures, la nouvelle grille est nécessaire pour établir un conflit sur le bit suivant entre périodes différentes ; dans 2 728, les anciennes grilles suffisaient déjà à produire ce conflit. C’est une distinction de mécanisme, pas un motif à optimiser sur les résultats BTC.

Reproduction : `node research/trame_parallel/valid_rhythm_admission_certificate.js`. Aucun ajustement, réserve inchangée.
