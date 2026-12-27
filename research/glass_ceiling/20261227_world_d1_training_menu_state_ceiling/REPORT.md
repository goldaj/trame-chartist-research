# Plafond du menu COUNT par état observable

[Protocole](PROTOCOL.md) gelé au commit b685c7e50e9bce3ec48a26b6b45d731e96501860. Les 28 scores conjoints des sept experts × quatre actifs sont reproduits exactement, 84 rejeux et diagnostics (pas nouveau marché). Fixtures PASS, cohérence des décisions par état. Oracle non causal, optimisé sur la réponse donnée.

| Cible/fenêtre | N | Meilleur expert ex post | Oracle par origine | Oracle état | Oracle état+mois | Oracle état libre |
|---|---:|---:|---:|---:|---:|---:|
| BTC 2020–2021 | 731 | 59.495 % | 79.268 % | 59.495 % | 64.106 % | 59.495 % |
| BTC 2020–2020 | 366 | 60.151 % | 79.239 % | 60.561 % | 64.929 % | 61.302 % |
| BTC 2021–2021 | 365 | 58.973 % | 79.360 % | 58.973 % | 63.110 % | 58.973 % |
| ETH 2020–2021 | 731 | 57.828 % | 72.529 % | 58.684 % | 63.216 % | 58.684 % |
| ETH 2020–2020 | 366 | 57.947 % | 72.922 % | 58.209 % | 63.727 % | 58.209 % |
| ETH 2021–2021 | 365 | 58.139 % | 72.133 % | 60.009 % | 62.697 % | 60.009 % |
| XRP 2020–2021 | 731 | 57.716 % | 69.478 % | 58.278 % | 62.832 % | 58.278 % |
| XRP 2020–2020 | 366 | 60.549 % | 71.625 % | 60.676 % | 66.211 % | 60.676 % |
| XRP 2021–2021 | 365 | 55.912 % | 67.355 % | 56.814 % | 59.507 % | 56.814 % |
| LTC 2020–2021 | 731 | 54.710 % | 69.248 % | 54.710 % | 60.230 % | 54.710 % |
| LTC 2020–2020 | 366 | 57.345 % | 71.246 % | 57.345 % | 62.987 % | 57.345 % |
| LTC 2021–2021 | 365 | 52.044 % | 67.195 % | 52.655 % | 57.360 % | 54.947 % |

**BTC 2020/21 :** 6 signatures distinctes, 5 états de désaccord, 367 origines à choix possible. Oracle origine79,268 %, mais oracle statique par état (même en autorisant n'importe quelle direction) **59,495 %**, exactement meilleur expert ex post. **La cible 60 % est donc hors d'atteinte sur ces 731 jours pour tout classificateur statique ne voyant que ces huit états**, même parfaitement ajusté sur leurs réponses. Ceci est un plafond empirique à cohortes données, pas théorème sur marché futur. Le calendrier état+mois augmente le plafond à64,106 % en utilisant les réponses : aucun sélecteur causal déduit. Les autres actifs ont aussi plafond statique <60 % sur l'ensemble : ETH58,684 %, XRP58,278 %, LTC54,710 %. Des états supplémentaires pertinents ou un changement temporel détectable sont indispensables sur ces dates. Un oracle mensuel ne garantit pas qu'un état de régime soit prévisible avant son mois. [Agrégats](metrics.json), [code](run.py), septième argument = JSON des scores agrégés des quatre cibles, aucun cas/prix/poids publié, réserve fermée.
