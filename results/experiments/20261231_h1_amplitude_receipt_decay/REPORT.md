# H+1 · Stress de réception : l'amplitude exponentielle ne dépend pas uniquement de l'actualisation immédiate

Preregistration `8ed6490f89f228e73ad4bce480a9eedc7b5ca3e8`. Deux fenêtres contiguës localement, 1 335 origines chacune, 16 scores (4 parents à parité exacte, 12 nouveaux). Entrées BTC déjà qualifiées, 16 empreintes, 364 contrôles de préfixe et 16 troncatures / perturbations de la réponse actuelle. Deux exécutions identiques (2,490 et 2,343 s), SHA256 du JSON `4b1797f43b9540be36679f8eb6407e278707e2719cee1747aaa3a52115166738`. Réserve fermée.

| Fenêtre | Bras | Brier ordinal | Logloss | Amplitude exacte % | Token conjoint % | Borne gain Brier vs NOW |
|---|---|---:|---:|---:|---:|---:|
| 2019AugSep | CTX-720-NOW | 0.159250 | 1.477441 | 30.637 | 17.004 | — |
| 2019AugSep | CTX-720-INPUT | 0.158220 | 1.470474 | 31.311 | 17.303 | -0.000139 |
| 2019AugSep | CTX-720-UPDATE | 0.159389 | 1.477507 | 31.386 | 17.378 | -0.000203 |
| 2019AugSep | CTX-720-BOTH | 0.158406 | 1.471111 | 31.760 | 17.753 | -0.000405 |
| 2019AugSep | CTX-2160-NOW | 0.160927 | 1.484034 | 30.187 | 16.330 | — |
| 2019AugSep | CTX-2160-INPUT | 0.160417 | 1.479922 | 31.161 | 16.779 | -0.001211 |
| 2019AugSep | CTX-2160-UPDATE | 0.160960 | 1.483998 | 30.637 | 16.479 | -0.000052 |
| 2019AugSep | CTX-2160-BOTH | 0.160496 | 1.480238 | 31.685 | 16.929 | -0.001305 |
| 2019NovDec | CTX-720-NOW | 0.155226 | 1.441516 | 28.914 | 16.330 | — |
| 2019NovDec | CTX-720-INPUT | 0.155440 | 1.442164 | 29.738 | 16.704 | -0.001438 |
| 2019NovDec | CTX-720-UPDATE | 0.155315 | 1.442039 | 29.363 | 16.779 | -0.000165 |
| 2019NovDec | CTX-720-BOTH | 0.155691 | 1.443740 | 29.963 | 17.004 | -0.001749 |
| 2019NovDec | CTX-2160-NOW | 0.156080 | 1.444177 | 30.037 | 16.629 | — |
| 2019NovDec | CTX-2160-INPUT | 0.157027 | 1.449611 | 31.086 | 17.828 | -0.002773 |
| 2019NovDec | CTX-2160-UPDATE | 0.156101 | 1.444268 | 30.487 | 16.929 | -0.000042 |
| 2019NovDec | CTX-2160-BOTH | 0.157124 | 1.450170 | 31.536 | 18.127 | -0.002896 |

**0/12 borne Brier positive** face à NOW. Le décalage d'entrée donne un Brier ponctuellement meilleur en août-septembre mais moins bon novembre-décembre. En particulier, CTX2160 récent NOW .156080, INPUT .157027, UPDATE .156101, BOTH .157124. En revanche les 12 exactitudes conjointes ponctuelles augmentent (pas de borne appariée sur ce critère), dont 16,629→18,127 % pour BOTH2160 récent, alors même que la distribution est moins bien calibrée. Ne pas convertir ces hausses exactes en gain validé, ni choisir le délai à partir du test. La réponse en retard seule est moins perturbatrice en Brier que l'entrée en retard récente. La direction demeure identiquement LAST (54,954/57,019 %), donc aucune progression directionnelle. Stress simulé et non délai de réception réel. Le contexte retardé est utilisé uniquement pour la lecture du compte : les réponses restent attribuées à leur cellule canonique. Cela ne démontre pas qu'un apprentissage de cellules décalées fonctionnerait.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
