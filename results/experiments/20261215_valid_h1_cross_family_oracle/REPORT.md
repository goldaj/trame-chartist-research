# VALID H1 : réunir analogues et tokens actualisés élargit l’oracle à 80,54 %

[Protocole](PROTOCOL.md) · [rejeu](check.py) · [métriques](metrics.json). Entrées dans l’ordre : [analogues](../20261215_h1_recurrence_neighbor_decoder/check.py), [base préquentielle](../20261215_preq_next_token_multi_strategy/check.py), [token exact](../20261215_preq_multinomial_exact_token/check.py). Seuils et empreintes gelés, sept vecteurs distincts, aucun constant ou exactement opposé à un autre.

| Sur 17 520 h de 2020–21 | Précision directionnelle équilibrée |
|---|---:|
| CUT | 55,31 % |
| Oracle CUT et analogues/ridge, cinq sorties | 73,73 % |
| Oracle CUT et deux modèles de token actualisés | 69,09 % |
| Oracle des sept sorties | **80,54 %** |
| Vote causal majoritaire des sept | **54,91 %** |

L’union atteint **80,24 %** en 2020 puis **80,88 %** en 2021 si elle choisit en connaissant chaque réponse. Ajouter les deux modèles de token rend accessibles **1 200 réparations** absentes du menu analogue (460 et 740 par année). Le contenu en excès sur la quantité de bascules est modeste : **+6,81 points** disponibles contre une médiane **+6,53** en faisant tourner les deux sorties ensemble dans les strates mois × consensus analogue ; 4/512 rotations égalent ou dépassent. Le témoin est rétrospectif et non admissible comme expert. L’instrument déployable ici, un vote simple sans réponse future, fait moins bien que CUT. La complémentarité est un objectif pour un sélecteur futur, pas un modèle à 80 %. Réserve 2022–2026 fermée.
