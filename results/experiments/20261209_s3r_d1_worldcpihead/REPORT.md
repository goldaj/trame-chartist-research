# D1-822 · WORLDCPIHEAD

**Le chiffre initial de l’inflation qualifie un petit test, mais ne bat pas TWIN.** Le retrait de l’exigence de quatre mois contigus ne réintroduit aucune édition corrigée du [BLS](https://www.bls.gov/bls/news-release/cpi.htm). La fenêtre d’apprentissage élargie, propre à ce protocole, admet les dates jusqu’au 10 juin 2021, puis applique la purge ; test de juillet à décembre sur les **170 dates communes**, comprenant six éditions CPI. Le TRAIN compte 178 dates, six éditions et dix dates à moins de 48 heures d’une annonce ; même nombre de dates proches d’une annonce dans l’évaluation. Ce sont des événements peu nombreux, pas 170 observations macro indépendantes.

| Bras sur 170 dates communes | Précision équilibrée |
|---|---:|
| TWIN gelé | **54,40 %** |
| Trois marchés relationnels, sans CPI | 46,37 % |
| CPI seul en correction de TWIN | 53,04 % |
| Trois marchés + âge et fenêtre d’annonce | 46,93 % |
| Trois marchés + CPI additif | 52,04 % |
| Trois marchés + CPI et relations avec la dernière publication | 49,68 % |
| Trois marchés + CPI et relations avec le signe de l’édition précédente | 48,45 % |

Les relations courantes font **+3,31 points** face aux trois marchés seuls sur ce sous-ensemble, mais **−4,72 points** face à TWIN (IC95 % par mois **[−8,91 ; −1,31]**, seulement six mois), et moins bien que l’ajout additif. Brier du bras relationnel 0,26194 contre 0,24959 pour TWIN. Les 57,42 % du token à trois marchés dans D1-818 ne sont pas un score comparable : dates **et** fenêtre TRAIN changent, et le même bras tombe ici à 46,37 %. Ce test ne retient pas l’ajout inflation comme amélioration. Garder publiés les échecs et tester ultérieurement un support plus long avec actifs non crypto qualifiés, pas le même lot réoptimisé. Aucun nouveau découpage canonique.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/worldcpihead_d1_822.py) · [Métriques et empreintes](metrics.json). Deux répliques cohérentes. Données individuelles privées, réserve 2022–26 fermée.
```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/worldcpihead_d1_822.py /tmp/trame-worldcpihead-d1
```
