# Veto en ombre après corrections activées : pas de transport

Préenregistration `07d82f29b37d48c9fb6cb237541afb8140cffa1b`. 224/224 BA parent et 8/8 oracles reprennent exactement les agrégats (tolérance 1e−12), 56 scores nouveaux. 16 SHA, 3 714 fixtures dont 385 spécifiques à l'hypothèse (perturbations de labels, délai, sous-ensemble des flips), 184 préfixes. Deux replays 11,060 et 12,369 s identiques SHA-256 `95c5bb32a165be887241de4d48b7992a7c6e8a98bd4a17527a64f31026b242b9`. Une proposition nominale est évaluée dans l'ombre après la résolution, même lorsque veto, aucun retour du futur. Les diagnostics rétrospectifs ne sont pas un score de stratégie.

| Actif / fenêtre | LAST | Nominal | LAST-err | TWO-err | CTX | CTX-TWO | Delay7 | CTX-delay7 | GOOD contrôle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51.005 | 51.022 | 51.304 | 50.756 | 51.587 | 51.038 | 51.055 | 51.869 | 50.457 |
| BTC 2020–21 | 57.362 | 58.891 | 58.088 | 58.765 | 57.962 | 58.664 | 57.962 | 58.238 | 58.165 |
| ETH 2019 | 56.510 | 55.031 | 55.922 | 55.619 | 55.638 | 55.335 | 55.922 | 55.922 | 55.883 |
| ETH 2020–21 | 55.271 | 56.404 | 55.671 | 56.376 | 56.017 | 56.349 | 56.072 | 56.141 | 56.003 |
| XRP 2019 | 58.100 | 55.407 | 57.360 | 57.210 | 56.991 | 56.584 | 56.735 | 56.735 | 55.852 |
| XRP 2020–21 | 56.684 | 57.433 | 56.776 | 57.242 | 57.486 | 57.677 | 56.082 | 56.792 | 57.341 |
| LTC 2019 | 53.709 | 54.407 | 53.363 | 54.144 | 53.086 | 53.604 | 53.896 | 52.808 | 54.474 |
| LTC 2020–21 | 53.245 | 53.661 | 52.218 | 53.325 | 53.011 | 53.408 | 53.224 | 53.498 | 54.688 |

## BTC récent : retirer des bascules ne retire pas nécessairement des dommages

43 bascules nominales, 27 réparations/16 dommages. Plafond du veto parfait 61,146 %, au moins 8 dommages retirés sans perdre de bonnes réparations. Aucun bras causal nouveau n'en retire huit : maximum cinq dans les six bras d'erreur, et chacun retire également de bonnes réparations. Le contrôle inversé retire onze dommages mais seize bonnes réparations ; le budget seul n'explique rien.

| Bras | Réparations retirées / dommages retirés | BA % | Borne vs LAST pp | Borne vs nominal | Borne vs PEER | Borne vs RAW |
|---|---:|---:|---:|---:|---:|---:|
| SHADOW-LAST | 11/5 | 58.088 | -0.402 | -1.556 | -1.713 | -1.190 |
| SHADOW-TWO | 3/2 | 58.765 | 0.081 | -0.639 | -0.903 | -0.386 |
| SHADOW-CONTEXT | 12/5 | 57.962 | -0.532 | -1.755 | -1.941 | -1.432 |
| SHADOW-CONTEXT-TWO | 4/2 | 58.664 | 0.075 | -0.770 | -1.008 | -0.567 |
| SHADOW-DELAY7 | 12/5 | 57.962 | -0.366 | -1.807 | -2.009 | -1.540 |
| SHADOW-CONTEXT-DELAY7 | 10/5 | 58.238 | -0.135 | -1.505 | -1.671 | -1.248 |
| SHADOW-GOOD-CONTROL | 16/11 | 58.165 | 0.048 | -1.958 | -2.327 | -1.604 |

TWO et CTX-TWO gardent une borne faiblement positive vs LAST mais dégradent le nominal ; aucune borne positive vs PEER ou RAW. En 2019, SHADOW-CONTEXT-DELAY7 retire 1R/4D, BA51,869 % vs nominal51,022 %, borne −0,014 pp vs nominal ; plafond parfait 53,781 %. Aucun transport. ETH récent et XRP récent ne passent pas tous témoins ; XRP 2019 TWO retire 3R/9D et gagne +0,496 pp de borne vs nominal mais −2,680 pp vs LAST ; même test récent 57,242 % et borne −0,802 vs nominal. Le témoin inverse peut être meilleur (ETH 2019 et LTC récent), donc pas d'identification du risque de correction via ce simple historique. Les 56 évaluations sont négatives selon le critère préfixé. Réserve fermée ; aucun TWIN par origine ni rentabilité inférée. Ne pas retuner les profondeurs ou délais sur ces résultats.

Rejouer `python run.py trame-j1-bitstamp-source.EogYfw trame-d1-btc-later.6M00oh trame-d1-eth-source.yZZk39 trame-d1-eth-later.NMAzZ5 trame-j1-xrp/daily trame-j1-ltc/daily`. Agrégats uniquement.
