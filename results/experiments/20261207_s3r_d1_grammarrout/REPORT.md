# D1-335 GRAMMARROUT — potentiel de complémentarité et premier routage causal

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/grammarrout_d1.py) · [Agrégats et empreintes des candidats](metrics.json)

Registre de 334 cycles antérieurs : 71 sans archive, 223 sans les champs requis, **40 candidats** de décision distincts et strictement alignés sur t/y/prior/base, plus TWIN. Chaque archive fournit au plus sa sortie `cross`, pas son meilleur bras choisi après coup. Le filtre vérifie l'alignement, pas une indépendance de publication : les candidats réutilisent l'histoire explorée. Ne pas traiter les 294 écartés comme des échecs de performance.

**Complémentarité, pas prévision.** Sur 1 826 jours, au moins une des 40 sorties diverge de TWIN sur 1 104 jours. Une sélection qui verrait déjà le lendemain pourrait réparer 498 erreurs et atteindre **81,66 %** sans jamais gâter une bonne réponse. C'est uniquement la borne du pool testé sur cette cohorte, pas un score atteignable démontré. Sur les 1 706 jours communs ajustables, la borne descriptive est 83,34 % ; la cible est évaluée sur l'ensemble, pas sur ce sous-groupe.

| Sélecteur | Précision directionnelle équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Choix par quatre situations observables | 54,122 % |
| Choix sans contexte | 53,953 % |
| Situations d'une semaine auparavant | 53,741 % |

Sélecteur contextuel : 23 réparations contre 29 dégradations, +0,170 point sur le sélecteur sans contexte (IC95 mensuel [−0,724 ; +1,177]), −0,398 point contre TWIN (IC [−1,145 ; +0,362]). 380 jours routés hors TWIN (52 décisions binaires effectivement changées). Brier 0,247639 contre 0,247736, perte de prévision 0,993187 contre 0,993464 bit/origine ; écarts descriptifs. Le contraste entre potentiel oracle et gains réels indique le bon problème : reconnaître les désaccords utiles **avant** de connaître le label. Un routeur testé plusieurs fois sur ces mêmes jours ne peut pas servir de confirmation.

Fixture refus de sélection si le gain se retourne dans la deuxième partie de TRAIN. Cohorte Bitstamp 2017–21 ; 20 jours d'embargo externe et interne, 90 TRAIN minimum, 2 000 rééchantillonnages mensuels (seed 20261207), deux répétitions exactes. Aucune réserve ni publication des prévisions unitaires. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/grammarrout_d1.py daily335/a` avec archives alignées décrites dans le fichier de résultats.
