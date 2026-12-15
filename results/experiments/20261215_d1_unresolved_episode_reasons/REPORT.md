# J+1 — Le « non résolu » était presque toujours une simultanéité horaire

Sur **162** jours non résolus parmi les fenêtres complètes, **157 (96,91 %)** correspondent à des frontières enregistrées dans la même heure. Deux jours n’ont pas d’ouverture observée et trois ont une ouverture sans fermeture avant la coupure. Aucune censure gauche dans ces deux lots selon la règle gelée ; les fenêtres manquantes restent séparées.

| Direction équilibrée BTC/USD | 1er semestre 2021 | 2e semestre 2021 |
|---|---:|---:|
| TWIN | **56,95 %** | 54,48 % |
| Type fusionné d’origine | 52,89 % | **55,74 %** |
| Type avec quatre causes de non-résolution | 52,89 % | 55,18 % |
| Durées sans syntaxe | 55,19 % | 55,14 % |

Séparer les cas ne change aucune direction au premier semestre et perd 0,56 point contre le type fusionné au second. L’écart à TWIN de +0,70 sur le second a un intervalle [−2,57 ; +3,63], sans réplication. Le diagnostic suggère une limite de résolution horaire, pas une absence d’activité dans ces fenêtres. Tester une horloge plus fine nécessiterait de véritables observations avant la coupure, sans donner arbitrairement un ordre aux frontières dans la même heure.

Le rabattement de l’alphabet raffiné reproduit les anciens types à l’identique, les bascules du parent sont vérifiées et le précontrôle UTC passe. Mêmes 181 et 184 cibles, aucune réserve. Rejeu sous verrou D1, un fil : `PYTHONPATH=. python check.py base.py dossier_ETHBTC dossier_BTCUSDT`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et empreintes](metrics.json).
