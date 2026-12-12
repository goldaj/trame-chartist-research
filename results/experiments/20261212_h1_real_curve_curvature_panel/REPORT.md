# H1 — La courbure réelle normalisée ne bat pas le 10 ans déjà testé ni CUT

**17 088 heures** de support commun, mais seulement **489 éditions distinctes** (TRAIN 17 249 h, 495 éditions). Horloge simulée du pilote officiel, aucun millésime d’origine prouvé. Tous les bras reviennent à CUT sur les dernières 26 712 heures non couvertes de sa cohorte de référence.

| Bras sur mêmes heures | BA | Réparées / dégradées | Gain face à CUT, IC 95 % mensuel |
|---|---:|---:|---:|
| CUT | 53,714 % | — | référence |
| Courbure relative 7/20 ans | **53,622 %** | 32 / 51 | [−0,206 ; +0,036] pp |
| Courbure brute | 53,523 % | 70 / 100 | [−0,339 ; −0,038] pp |
| Pentes 5→10 et 10→30 normalisées | 53,538 % | 149 / 167 | [−0,362 ; +0,015] pp |
| Âge et jour seuls | 53,563 % | 65 / 91 | [−0,304 ; +0,002] pp |
| Courbure retardée d’une édition | 53,646 % | 16 / 29 | [−0,182 ; +0,044] pp |
| Courbure avec extraction au-delà de 2,2/1 pb | 53,656 % | 35 / 48 | [−0,169 ; +0,061] pp |

Le primaire fait **−0,092 point**, un peu moins bien que son retard ; seul résultat valide : ce nouvel encodage ne gagne pas. La première variation du 10 ans testée sur ce lot faisait 53,703 % (pas une preuve de contraste entre paramètres ni confirmation). Sur toute la cohorte avec repli CUT, primaire 55,675 % vs 55,714 %. Ne pas réoptimiser les seuils sur ce lot. Ce test n’empêche pas d’explorer des sources indépendantes aux horaires et méthodes attestés.

Reproduire : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis racine d’archives pré-2022, [pilote précédent](../20261212_real_yields_first_panel/pilot.py) renommé `pilot_input.py`, quatre XML du Trésor dont l’empreinte est vérifiée. [Protocole](PROTOCOL.md). Aucun accès réservé.
