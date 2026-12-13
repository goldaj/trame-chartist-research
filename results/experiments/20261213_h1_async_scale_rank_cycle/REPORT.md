# H1 · Le calendrier fabrique la plupart des cycles de rang multi-échelles

On classe les amplitudes relatives des bougies closes à 5, 15 et 60 minutes. Un classement strict au même instant ne peut pas cycler. Sur **8 642** fenêtres comparables de 2021, mettre à jour une arête par heure donne pourtant :

| Calendrier des comparaisons | Fermetures | Dont cycle encore présent au pas suivant |
|---|---:|---:|
| A/B, B/C, C/A | 4 262 | 1 554 / 3 183 |
| A/B, C/A, B/C | 4 298 | 1 640 / 3 210 |

Le plus instructif : les deux calendriers ne ferment ensemble que sur **2 059** fenêtres, et choisissent le **même pas** sur seulement **330**. Leur comportement diffère sur **6 171** dates. L’union des fermetures ne signifie pas davantage d’informations économiques : le même flux d’amplitudes et les mêmes origines produisent déjà ces écarts sans aucune seconde source de marché. Sur les fenêtres qui ferment sous les deux calendriers, le plafond idéal (969 erreurs CUT réparées, aucune casse) est **64,870 %**, pas un score. Si la fermeture exige le même pas, **330** dates ne suffisent pas : même toutes réparées au poids de classe maximal, le plafond est **57,627 %** sur l’année (CUT **53,807 %**). Ne pas entraîner un arbitre sur une horloge fabriquée avant de qualifier de vraies heures de réception et de comparer à un témoin d’âge. Aucune réserve ni fit. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques](metrics.json).