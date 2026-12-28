# Transfert horaire · unanimité de dominance grossière multi-actifs

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).

**Le résultat J+1 ne se transporte pas à H+1.** 42 évaluations (14 décisions × 3 actifs), 1 429 origines TRAIN et 1 429 DEV pour chacun, mêmes dates et cibles. Douze archives Bitstamp natives SHA-256 conformes ; trou d'octobre exclu, aucune donnée future ni réserve. Le résultat quotidien 60,524 % reste exploratoire sur 2020/21, pas un seuil validé. Comparaison horaire aux témoins locaux LAST et COUNT, pas CUT apparié.

| Actif | LAST BA | COUNT BA | OWN-COARSE | PEER-COARSE | UNION | UNANIMITY | R/H unanimité vs COUNT | borne Δ vs COUNT (pp) | oracle union (non causal) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 56,902 % | 55,510 % | 55,916 % | 53,020 % | 53,167 % | 55,769 % | 28/25 | -0,575 | 67,227 % |
| LTC | 53,355 % | 53,355 % | 53,880 % | 50,612 % | 51,295 % | 53,196 % | 7/9 | -0,594 | 66,298 % |
| ETH | 55,160 % | 54,392 % | 54,701 % | 54,399 % | 54,831 % | 54,269 % | 8/10 | -0,700 | 59,196 % |

BTC : 53 modifications conjointes, +3 réponses justes nettes, +0,259 point de BA contre COUNT mais −1,133 point contre LAST (borne −2,238). Le PEER-COARSE seul coûte 35 réponses nettes. OWN-ROB présente une borne descriptivement juste positive contre COUNT (+0,006 pp) mais reste sous LAST, borne −1,597 pp. LTC/ETH : unanimité légèrement défavorable aux deux témoins. L'oracle rétrospectif sélectionnant uniquement les réparations disponibles dans l'union dépasse 60 % pour BTC et LTC ; il ne constitue pas un sélecteur causal. Ne pas modifier le nombre de pairs, le seuil, les rangs ni la durée sur ce lot exploratoire.

**Contrôles** : 16 807 mots synthétiques, 6 000 différences ROB/COARSE, 84 035 contrôles de préfixe par mise à jour incrémentale indépendante. Deux sorties finales identiques SHA-256 `17b905ffdc652c1dc2af547617d8abd73dbae0a8252e2ae322eeb1f0258eec5b`. Une première exécution a été suivie de l'ajout du contrôle préfixe prévu, sans modification de modèle ; les scores vérifiés restent identiques. Un seul thread CPU, chaque exécution sous 60 s. Code reproduit depuis les archives déjà qualifiées, seuls agrégats publiés. Aucun 60 % confirmé, aucune promotion, aucune réserve ouverte.
