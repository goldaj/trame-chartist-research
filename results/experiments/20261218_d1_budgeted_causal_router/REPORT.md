# TRAME : cinq changements d'expert à J+1, sans connaître la suite

**Le routeur ne passe pas la sélection.** L'[oracle](../20261218_frozen_oracle_switch_cost/REPORT.md) obtenait 60,36 % à J+1 avec cinq changements décidés après coup. Ici, à chaque décision, les experts sont classés selon leurs réponses déjà connues, avec oubli exponentiel et le même plafond de cinq changements. Le réglage est sélectionné avant d'ouvrir le lot de suivi.

| Demi-vie | Marge d'avance | Δ contre TWIN en 2018 | Δ contre TWIN en 2019 |
|---|---:|---:|---:|
| 14 jours | 0,02 | −2,21 pts | −0,55 pt |
| 14 jours | 0,04 | −3,57 pts | −0,43 pt |
| 56 jours | 0,02 | −1,63 pt | −0,48 pt |
| 56 jours | 0,04 | −3,27 pts | −2,01 pts |

Les quatre réglages perdent sur les deux fenêtres de sélection. Aucun n'est activé sur 2020/21 : **56,32 % sur 731 jours**, entièrement dû au repli TWIN, zéro changement ou bascule. Le témoin à étiquettes retardées de sept jours ne se distingue pas du repli puisqu'aucun réglage n'est retenu. Ce résultat exclut une promotion de cette petite famille ; il ne rend pas les changements de régime inexistants et ne montre pas que l'oracle était exploitable. Les prédictions de la banque étaient gelées avant cet audit ; les scores annuels de sélection ne sont pas un test indépendant du modèle en amont.

Pas de réserve 2022–2026 ni de retouche des marges après résultat. [Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json).
