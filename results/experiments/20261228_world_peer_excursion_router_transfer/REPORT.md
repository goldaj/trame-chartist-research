# Transfert inter-actifs du routeur COUNTSTATE

[Protocole préalable](PROTOCOL.md), `03c8517cfd4c29adadc554ec8b9f3634ac36b954`. 16 fits experts (répliques), quatre routeurs locaux et quatre routeurs LOO appris sur 365 jours CAL 2019, huit groupes de 6 replays causaux (48). TEST 731 jours 2020/21. BTC LOCAL REFIT reproduit exactement le résultat antérieur. Des choix sur des marchés contemporains ne sont pas confirmations indépendantes.

| Actif / menu | COUNT | PEER | LOCAL | BTC-BORROW | LOO | GLOBAL |
|---|---:|---:|---:|---:|---:|---:|
| BTC FIXED | 59,011 % | 58,070 % | 58,824 % | 58,824 % | 58,257 % | 58,070 % |
| BTC REFIT | 59,011 % | 59,026 % | 59,893 % | 59,893 % | 58,144 % | 59,026 % |
| ETH FIXED | 57,591 % | 54,926 % | 56,846 % | 57,812 % | 56,403 % | 54,926 % |
| ETH REFIT | 55,506 % | 53,225 % | 55,244 % | 54,290 % | 53,460 % | 53,225 % |
| XRP FIXED | 57,716 % | 53,762 % | 55,840 % | 57,127 % | 55,452 % | 53,762 % |
| XRP REFIT | 57,538 % | 57,038 % | 57,525 % | 57,448 % | 56,860 % | 57,038 % |
| LTC FIXED | 54,710 % | 52,584 % | 53,278 % | 55,394 % | 52,584 % | 52,584 % |
| LTC REFIT | 51,533 % | 52,008 % | 52,924 % | 52,217 % | 52,230 % | 52,008 % |

**Pas de transfert robuste.** Aucune borne positive vs COUNT parmi les routeurs. La règle BTC calibrée active le même état relatif (214 dates chacune), mais modifie entre 24 et 72 décisions suivant cible et menu ; son application à ETH REFIT donne 54,290 % vs COUNT 55,506 %, XRP 57,448 vs 57,538, LTC 52,217 vs 51,533 (borne −1,308 pp). Sur BTC, la règle apprise sur ETH/XRP/LTC LOO donne 58,144 % REFIT vs 59,011 % COUNT, 63 changements et borne −3,191 points. Elle sélectionne plus d'états (4 vs 1), moins d'origines (147 vs 214) : dimension de routeur et activation sont différentes. Les meilleurs scores ponctuels LTC FIXED 55,394 % vs 54,710 % et ETH FIXED 57,812 vs 57,591 ont bornes négatives.

Ce contrôle ne réfute pas tout routage transférable. Il réduit la plausibilité d'une règle universelle identique de correction dans cet alphabet et confirme le rôle de l'époque/du menu expert. Aucun choix de règle, d'actif ou de seuil après TEST. Les 59,893 % BTC restent exploratoires et non confirmés ; réserve fermée.

[Code](run.py), [agrégats](metrics.json), deux sorties identiques SHA-256 `47949bae24bb32afd8ddc88e9019befc10600fa77f3e2fb4b45e5bbdfdf5d735`. Six archives dans ordre BTC deux périodes, ETH deux périodes, XRP/LTC, 16 empreintes validées. Aucun prix, poids, prévision individuelle ni ordre. TWIN gelé non apparié. Pas de promotion.
