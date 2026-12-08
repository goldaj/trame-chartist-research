# D1-623 ROTATIONSHELTER — ETH/BTC sélectionne un fragment BTC

**Gain nominal, non établi.** Choisir le bloc de quatre heures où ETH/BTC a le plus bougé conduit à 56,160 % à J+1 sur les 605 mêmes jours, face à 55,552 % pour TWIN. L'incertitude est large et le témoin qui choisit sur BTC seul est proche.

| Variante | Sur 605 origines communes | Sur les 1 826 jours |
|---|---:|---:|
| TWIN | 55,552 % | 54,521 % |
| Marges seules | 55,400 % | 54,470 % |
| Maximum BTC | 55,874 % | 54,648 % |
| ETH/BTC décalé | 55,804 % | 54,614 % |
| Maximum ETH/BTC | 56,160 % | 54,724 % |

722 jours couverts, 605 ajustés, repli TWIN ailleurs. Écart apparié vs TWIN +0,608 point, IC mensuel 95 % [−1,811 ; +3,247] ; contre maximum BTC +0,286 [−4,341 ; +4,281]. Au total, 45 corrections et 41 dégradations. Le maximum ETH sélectionne un bloc différent du maximum BTC sur 370 jours ; le témoin tourné le change sur les 605 jours. Le rendement BTC dans un bloc utilise le rapport dernière clôture / première ouverture, divisé pour l'efficacité par la somme des quatre amplitudes log horaires. Le ratio ETH/BTC n'indique ni un flux net ni le sens absolu d'ETH.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/rotationshelter_d1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.rotationshelter_d1 sortie`. Vérifié : 24 mois d'archives par empreinte, sélection distincte à entrées égales, ex aequo au premier bloc, neutralité de la mutation future. Deux replays exacts (0,68 et 0,56 s), pas de réserve 2022–26, d'ordre ou de rentabilité.