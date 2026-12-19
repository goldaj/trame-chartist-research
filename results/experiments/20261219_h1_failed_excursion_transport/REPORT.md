# H+1 : la clôture hors de l'enveloppe ne transporte pas un gain

Ajustement sur **8 732 heures 2018**, puis **2 873 heures de quatre mois 2019**, Bitstamp BTC/USD et étiquettes exactement appariées. Les bougies utilisées par les modèles refaits sont déjà closes depuis une heure à l'origine. Deux exécutions identiques, bootstrap de 2 000 tirages sur 120 blocs de jours UTC.

| Modèle | Exactitude équilibrée |
|---|---:|
| CUT gelé, mêmes dates | 57,22 % |
| Modèle natif simple | 51,11 % |
| Ajout des contacts de l'enveloppe précédente | 51,32 % |
| Ajout du maintien jusqu'à la clôture | 50,73 % |
| Les mêmes quatre indicateurs, vieux de 24 h supplémentaires | 50,89 % |

Le modèle qui distingue contact et maintien **dégrade 178 décisions et en répare 167** face au modèle des contacts. Écart −0,60 point, borne basse unilatérale −1,61 point. Face à CUT : −6,50 points, borne −8,58 points. Le candidat ne bat pas non plus le témoin retardé en score brut. **Pas de promotion ni recherche d'un seuil de secours sur ces mêmes dates.** Le contrôle teste une enveloppe H1, pas la séquence des deux clôtures minute. Aucune attestation de reçu historique ni accès à la réserve 2022–2026.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats et empreintes](aggregate.json).
