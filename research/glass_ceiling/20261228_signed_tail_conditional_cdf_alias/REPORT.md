# Alias exact du signe de TAIL et du percentile conditionnel par tiers

**Verdict : identité sur l'alphabet binaire complet**, mais pas sur ternaire avec zéro. [Protocole](PROTOCOL.md) gelé dans `b919279369ce0e7278ec91159362ba29d2f10ebf`, [code](run.js), [agrégats](metrics.json). 10125 compositions pondérées, 153 histogrammes, masses totales 3^16 ; comparaison de toutes les valeurs réalisables de H−L et H dans chaque histogramme.

| Alphabet | Histogrammes | Affectations | TAIL cellules distinctes / possibles | TAIL affectations différentes | REST cellules distinctes / possibles | REST affectations différentes |
|---|---:|---:|---:|---:|---:|---:|
| ±1 seulement | 17 | 65536 | 0/113 | 0 | 8/65 | 14016 |
| au moins un zéro | 136 | 42981185 | 86/1672 | 8205040 | 118/904 | 11373564 |

Le percentile médian de H−L, découpé en tiers, reproduit exactement sign(H−L) sur les 65536 affectations sans zéro. Preuve finie par énumération des compositions et conservation des masses. Dans le ternaire, des désaccords existent uniquement si 1 à 6 positions sont nulles sur cet alphabet ; par exemple histogramme 3 négatifs/1 zéro/12 positifs, H−L=−1 : signe négatif mais percentile central. REST diffère même sur binaire (14016/65536, 21,387 % sous affectations uniformes binaires). Ceci explique pourquoi changer TAIL-RAW en TAIL-CDF n'a pas créé de nouveau signal en l'absence de zéros : le lot J1 observait seulement trois symboles distincts sur les six DEV. On ne déduit pas la fréquence de zéros réelle de ces masses synthétiques. Nul uniforme conditionnel, pas p-valeur marché ; résultat spécifique à n16, groupes4/4/8 et tiers, pas identité pour autres seuils. Aucun marché ni fit, réserve fermée.
