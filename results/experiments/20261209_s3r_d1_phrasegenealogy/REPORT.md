# D1-652 · PHRASEGENEALOGY — dater la dernière occurrence

**Pas de gain.** À J+1, 53,385 % contre 53,817 % sans âge, 53,724 % pour le dictionnaire inversé et 54,521 % pour TWIN. Même cohorte de 1 826 jours ; écart contre TWIN −1,135 point (intervalle par mois [−2,952 ; +0,627]), 127 corrections et 145 dégradations. Brier 0,248098 contre 0,247736 pour TWIN.

Le témoin change la lecture de l'âge sur 1 449 des 1 706 lignes ajustables (84,94 %) sans changer les fréquences. Malgré cette distinction, la récence ne donne pas ici un meilleur classement des directions. Deux champs, chacun âge normalisé multiplié par le signe moyen, avec catégorie d'absence à 29 jours, pas un âge mesuré. Les 120 autres lignes restent à TWIN. Le test artificiel sépare deux phrases aussi fréquentes mais réapparues à des dates différentes ; une modification de prix postérieure à la fenêtre est sans effet. Aucune réserve consultée.

[Protocole](PROTOCOL.md), [agrégats et empreintes](metrics.json), [outil](../../../research/token_grammar/phrasegenealogy_d1_652.py). Replays identiques octet pour octet ; prédictions individuelles privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/phrasegenealogy_d1_652.py daily652/a`.
