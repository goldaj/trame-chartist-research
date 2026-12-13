# H1 — Aligner l’entraînement améliore les probabilités des rangs, pas leur direction

Sur les **25 391 heures** internes communes avant 2017, on a réajusté le même décodeur des rangs, avec exactement les exemples et le seuil du CUT interne. Le lecteur natif a été reproduit bit à bit ; il garde son propre seuil. Le changement de cohorte et de prévalence qui en découle n'a modifié que 278 décisions des rangs, bien moins que la simple substitution du seuil qui en modifiait 10 725.

| Bras | Précision équilibrée | Brier | Corrections / dégradations vs CUT interne |
|---|---:|---:|---:|
| CUT interne | **57,580 %** | **0,242909** | — |
| Rangs natifs | 55,574 % | 0,250967 | 2 307 / 2 817 |
| Rangs réajustés sur la même cohorte que CUT | 55,457 % | 0,246490 | 2 315 / 2 855 |

L’écart aux rangs natifs est −0,117 point [−0,250 ; +0,010], et au CUT interne −2,123 points [−2,620 ; −1,595], IC mensuels appariés. Parmi les corrections prospectivement non identifiées, 2 250 sont communes, 65 propres à la version alignée et 57 à la native. La meilleure calibration globale ne crée pas un lecteur directionnel plus fort. La comparaison d’alignement est désormais exploitable sans confusion de seuil ; ces rangs ne suffisent pas à eux seuls comme nouvelle source.

[Protocole](PROTOCOL.md) · deux réexécutions exactes, 35 plis et garde horaire hérités du CUT interne. Aucun seuil optimisé, aucune lecture de 2017–21 ni de la réserve, aucune prévision individuelle publiée.