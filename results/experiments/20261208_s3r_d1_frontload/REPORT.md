# D1-444 FRONTLOAD

La position de la moitié de la masse absolue des mouvements est encodée après la fermeture complète de chaque bloc de quatre heures. Le signe à ce point est opposé au signe final dans 14,70 % des blocs. Inverser le chemin sans changer ses marges change les champs d'ordre dans 1 671/1 706 fenêtres (97,95 %) ; échanger les deux lettres centrales en change 1 528 (89,57 %). Face aux marges, les champs changent 55 prévisions.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Masse et signe, ordre réel | 52,775 % | 0,248136 |
| Ordre interne inversé | 53,097 % | 0,248065 |
| Lettres internes échangées | 52,512 % | 0,248035 |
| Marges seules | 52,868 % | 0,247958 |
| TWIN | 54,521 % | 0,247736 |

Contre TWIN, écart −1,746 point, IC95 apparié par mois [−3,361 ; −0,280]. Réel−marges −0,093 [−0,934 ; +0,680]. La position temporelle est distincte du bilan net, mais n'ajoute pas d'information directionnelle établie pour ce décodeur.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/frontload_d1.py). Bitstamp 2017–21 ; plis mensuels, seuil et repli TWIN conservés, réserve 2022–26 fermée. Fixtures vérifiées. Deux exécutions donnent les mêmes octets pour les métriques et les prédictions privées. Aucun ordre.

Depuis la racine du corpus : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/frontload_d1.py daily444/a` ; répéter avec `daily444/b` et comparer les fichiers.
