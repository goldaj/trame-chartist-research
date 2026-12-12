# H+1 — les arbres changent l’effet du volume, sans battre CUT

Sur les **43 800 mêmes heures** et **43 809 origines TRAIN**, CUT reste à **55,714 %**. Les matrices et le bras logistique reproduisent le test initial à l’identique.

| Encodeur | Logistique | Arbres bornés |
|---|---:|---:|
| Socle 4 champs | 55,543 % | 55,449 % |
| Socle + résidu de rang de volume | 55,431 % | 55,486 % |

Le résidu coûte **0,112 pt** à la logistique mais rapporte **0,037 pt** aux arbres. Interaction **+0,149 pt** (IC95 hebdomadaire apparié **[+0,031 ; +0,267] pt**, descriptif), donc ce que le modèle fait du token compte. Mais **le meilleur arbre reste −0,229 pt sous CUT** (IC [−0,437 ; −0,031] pt). À encodeur identique, arbre résidu vs logistique résidu : **+0,055 pt** (IC [−0,147 ; +0,250] pt). Son Brier 0,245740 est aussi sous-performant face à CUT 0,245642. Ce résultat n'autorise ni promotion ni augmentation de la taille décidée sur le score.

Protocole avant score `de70f6a`, code `42ee804`. Arbres max profondeur 2, 48 itérations ; correction, marge, seuil et cohortes inchangés. Largeurs et SHA contrôlés ; deux relectures CPU identiques. [Programme](check.py) · [Agrégats](metrics.json). Réserve fermée.