# D1-111 · FEDDAY

**54,56 %** en gardant sept jours la réaction BTC au communiqué de la Fed, contre **54,52 %** pour TWIN, écart +0,043 point (IC apparié mensuel 95 % [−0,59 ; +0,67] point). Trois années gagnantes face à chaque témoin, pas de gain établi.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN gelé | 54,52 % | 0,247736 |
| Réponse initiale à effet décroissant | 54,56 % | 0,247716 |
| Signe inversé | 54,37 % | 0,247803 |
| Faux jours à +7 j | 54,12 % | 0,247665 |

39 réunions, 273 origines couvertes et 38 décisions modifiées (2,08 % de masse équilibrée), trop peu pour combler 15,48 points sur cette cohorte, même toutes corrigées. La fenêtre débute après 17 h Eastern, au premier minuit UTC admissible ; les horaires d'annonce effectifs n'ont pas tous été vérifiés individuellement. Les deux horizons ne forment pas deux validations indépendantes. Fixtures horaire d'été et hiver, minuit UTC, échéance, trou et futur ; TWIN et replay bit à bit. Aucun gain promu, aucune réserve ouverte ni donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_111_FEDDAY.md) · [Code](../../../research/s3r_d1/fedday.py) · [Agrégats et empreintes](metrics.json) · [Source FOMC épinglée et pilote H1](../20261207_s3r_exotic_fedpulse/REPORT.md). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.fedday --out daily111`. Reconstituer auparavant TWIN D1-38.
