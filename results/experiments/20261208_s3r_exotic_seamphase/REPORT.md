# H1-670 SEAMPHASE : le retournement confirmé sur plusieurs découpes n'aide pas

Les quatre lectures partagent les mêmes heures mais décalent leurs frontières. On mesure le retournement de signe des blocs de quatre heures et sa destination à chaque jonction. Le témoin désaligne les phases de chaque colonne tout en conservant exactement ses trois fréquences. C'est un test de cohérence des frontières, pas de performance du prochain symbole.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Retournements alignés | 55,642 % | 0,245562 |
| Phases désalignées | 55,653 % | 0,245556 |
| Marges seules | 55,640 % | 0,245561 |
| CUT intact | 55,714 % | 0,245642 |

Sur 43 800 origines, 43 056 ont un pli ajustable. Désaligner modifie les champs de retournement sur 19 584 cas ajustables (45,48 %), mais seulement 155 décisions. Aux deux jonctions, 439 fenêtres chacune ont un retournement direct dans les quatre phases. Écart apparié vs CUT : −0,073 point, IC 95 % mensuel [−0,237 ; +0,085] ; vs témoin désaligné −0,011 point, [−0,073 ; +0,045]. Le léger écart de Brier face à CUT ne découle pas spécifiquement de l'alignement. Aucun gain directionnel établi.

[Protocole avant calcul](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/seamphase_h1.py), [références historiques et comparaison S3-R](../../../research/token_grammar/NEXT_RESEARCH_CYCLE.md). Depuis la racine avec dépendances projet et BLAS mono-thread : `python research/token_grammar/seamphase_h1.py exotic670/a`. Collision de marges, retournement synthétique et test de futur modifié réussis ; deux replays identiques octet pour octet, métriques et prédictions privées. Bootstrap de 2 000 rééchantillonnages mensuels, hachages dans les métriques. G1/G2/CX96 non rejoués dans ce test mécaniste, CUT est le témoin apparié. Données avant 2022 seulement, aucun ordre, aucune conclusion de rentabilité.
