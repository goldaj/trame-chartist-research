# D1-588 DOUBLECADENCE : attendre les deux voix retarde la coupe sans gain

Une phrase ferme quand le corps **et** les mèches ont inversé deux fois leur signe non nul. Le témoin autorise quatre inversions au total, même si elles viennent d'une seule voix ; le second témoin décale les mèches d'une heure connue. La queue reste ouverte à l'origine. Une barre qui apporte deux inversions est traitée simultanément.

| Bras | Direction J+1 équilibrée | Brier |
|---|---:|---:|
| Deux compteurs séparés, chacun ≥2 | 53,029 % | 0,247867 |
| Quatre inversions cumulées | 54,046 % | 0,247999 |
| Deux compteurs, mèches à −1 h | 53,081 % | 0,247904 |
| Marges seules | 53,597 % | 0,247772 |
| TWIN intact | 54,521 % | 0,247736 |

Sur 1 706 jours ajustables (1 826 au total), le double contrat change 1 371 découpes (80,4 %) et 245 décisions face au témoin à compteur unique. Il laisse en moyenne 3,44 heures ouvertes contre 2,34 ; 25 fenêtres n'ont aucune phrase close, contre zéro pour le témoin. Écart de direction face au compteur unique : −1,017 point, IC 95 % [−2,654 ; +0,679] ; face à TWIN −1,491 point [−3,099 ; +0,169]. L'alignement ne bat pas non plus les mèches retardées. Aucun gain établi.

[Protocole avant calcul](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/doublecadence_d1.py). Rejeu : `python research/token_grammar/doublecadence_d1.py daily588/a` avec dépendances projet et BLAS mono-thread. Fixtures de neutralité, simultanéité, quatre inversions d'une seule voix, préfixes immuables et perturbation future ; deux replays privés exacts. IC mensuels par 2 000 tirages et hachages dans les métriques. G1/G2/CX96 non rejoués dans ce test mécaniste. Aucun accès aux réserves ni marchés.
