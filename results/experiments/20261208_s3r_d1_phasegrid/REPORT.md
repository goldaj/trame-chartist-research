# D1-614 PHASEGRID — transfert de motifs à phase UTC constante

**Pas de gain.** Suivre le même créneau de quatre heures d'un jour au suivant ne bat ni les créneaux tournants, ni les marges, ni TWIN. La rotation conserve l'inventaire de chaque journée : la différence vient de l'appariement des créneaux, pas du nombre de signes de chaque type.

| Variante | Équilibrée | Brier | Champs |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Marges seules | 53,893 % | 0,247718 | 12 |
| Créneaux tournants | 53,758 % | 0,247914 | 16 |
| Phase UTC constante | 53,597 % | 0,248020 | 16 |

1 826 jours, 1 706 ajustés. La rotation change 1 826 vecteurs et 111 directions contre le candidat. Phase constante : 94 corrections et 109 dégradations face à TWIN. Delta vs TWIN −0,923 point, IC mensuel 95 % [−2,363 ; +0,514] points ; vs rotation −0,161 [−0,964 ; +0,669]. Ce test ne contredit pas toute saisonnalité horaire : il mesure seulement l'utilité de produits de signes par créneau pour cette cible.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/phasegrid_d1.py). Les 16 champs prévus sont 12 marges + 4 relations. Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.phasegrid_d1 sortie`. Tests : préservation d'inventaire, séparation synthétique, retrait d'une barre, mutation future et stabilité des cellules historiques. Replays 0,59 et 0,54 s, exacts sur JSON et archives privées. Aucune réserve 2022–26 ouverte, aucun ordre ni score de rentabilité.