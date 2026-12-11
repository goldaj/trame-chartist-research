# D1-1104 · Reflets à effacements incompatibles

Transposition de H1-1204 aux journées UTC entièrement closes. Une frontière apparaît quand les canaux signe et amplitude peuvent tous deux redevenir palindromiques en effaçant au plus une lettre, mais pas par le même effacement, après un accord antérieur.

- **53,953 % de précision équilibrée contre 54,521 % pour TWIN** sur 1 826 jours ; −0,568 point, IC mensuel 95 % [−1,681 ; +0,559]. Brier 0,247643 contre 0,247736. 1 000 clôtures, 124 décisions modifiées.
- Durée seule 53,775 %, premier échec conjoint 53,851 %, ordre inverse 53,682 %, entraînement dès 2012 : 54,156 %. Le meilleur score local brut parmi les comparatifs à coût ou durée gardés est à 54,453 %, sous TWIN.
- Aucun gain établi ; pas de grammaire supplémentaire. Contrôles sur trois dates UTC et double rejeu CPU exact. Bitstamp pré-2022, réserve 2022–26 fermée. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/paired_reflection_erasure_d1_1104.py) · [Mesures](metrics.json).
