# VALID · La forme des minutes précédentes ne déclenche aucun changement causal

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

Sur **6 626 désaccords TRAIN** (cibles closes avant 2020), le modèle lié au dernier bloc M1 et son témoin sur le bloc précédent apprennent quand suivre CENSOR plutôt que CUT. La fenêtre précède la décision avec une minute de garde. Les **2 027 désaccords** admissibles en 2020 et les **1 829** en 2021 sont tous couverts.

| Condition | 2020 / 8 760 h | 2021 / 8 760 h | Décisions changées |
|---|---:|---:|---:|
| CUT | 56,830 % | 53,807 % | — |
| Forme du dernier bloc | 56,830 % | 53,807 % | 0 / 0 |
| Forme du bloc précédent | 56,830 % | 53,807 % | 0 / 0 |
| Constante sur les désaccords | 56,830 % | 53,807 % | 0 / 0 |

Ce déplacement nul concerne la règle figée, **pas** la qualité du classement avant seuil, qui n’est pas évaluée dans cet essai. Le bilan ne contredit pas [l’écart de l’oracle au témoin](../20261214_valid_h1_censor_isolate/REPORT.md) et ne prouve pas qu’un autre signal saura identifier les corrections en temps réel. Prochaine vérification : rang du score à volume de bascules égal, avant tout réajustement de seuil ; retenir une stratégie seulement si elle bat les témoins sur plusieurs périodes. Rejeu CPU : `python check.py CUT54.npz CENSOR115.npz DOSSIER_BITSTAMP_M1`. Réserve fermée ; aucun résultat individuel publié.