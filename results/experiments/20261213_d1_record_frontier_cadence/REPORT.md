# D1 — Le rythme des records fait moins bien que son témoin et que TWIN

En moyenne, **7,89 records** par jour du côté haut ou bas. Le témoin préserve exactement leur ordre signé, leur dernier instant et le multiset des temps entre records ; il renverse seulement les durées. Le champ de cadence change dans **1 259 des 1 826 jours**, et la décision dans **67 jours** par rapport au témoin.

| Bras sur 2017–21 | Précision équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| TWIN | **54,521 %** | **0,247736** | — |
| Marges seules | 52,902 % | 0,247788 | 29 / 58 |
| Durées égales | 52,588 % | 0,247817 | 31 / 66 |
| Durées renversées | 53,419 % | 0,247809 | 42 / 61 |
| Durées réelles | 52,317 % | 0,247834 | 35 / 75 |

Les vraies durées perdent **1,102 point** contre leur témoin, IC apparié mensuel [−1,951 ; −0,263], et **2,204 points** contre TWIN [−3,524 ; −0,982]. Dégradation dans les deux classes. Ce résultat écarte cette représentation de rythme, pas le résumé par records pour répondre à une requête de première touche. Ne pas réoptimiser les durées sur ce lot.

[Protocole](PROTOCOL.md) · garde UTC, fixtures, compte et ordre des records conservés, deux replays identiques et repère TWIN identique bit à bit. Aucun score individuel ni réserve.