# J+1 · Les seules dates ADS de l’annexe ne suffisent pas

[Protocole](PROTOCOL.md) gelé avant calcul. Sur les **1 826** journées de 2017–21, TWIN fait **54,521 %** équilibré. On suppose un oracle qui répare toutes les erreurs TWIN si le calendrier d'une des 27 éditions ADS de l’annexe le permet. L'oracle ne connaît aucune valeur ADS et n'est pas réalisable : il utilise les labels uniquement pour compter la capacité après coup.

| Durée fixe | Origines uniques | Erreurs TWIN non-hausses / hausses | Plafond |
|---|---:|---:|---:|
| 1 jour | 27 | 9 / 3 | 55,207 % |
| 3 jours | 61 | 11 / 14 | 55,885 % |
| 7 jours | 114 | 24 / 30 | 57,470 % |
| 14 jours | 121 | 26 / 31 | 57,639 % |

Sept jours à quatorze n'ajoute que sept origines : les plages recouvrent le même épisode. Le résultat à un jour est plus serré qu'une borne qui supposerait à tort que les 27 journées sont toutes initialement erronées. Même à 14 jours, **aucune** méthode limitée à ce support et à la correction de TWIN ne peut atteindre 60 % dans cette cohorte, au mieux +3,119 points. Ce n'est pas une borne pour le classeur historique ADS complet, un autre apport en données ou un modèle qui traite aussi les autres dates. Ne pas entraîner un nouveau correcteur sur ces seules dates. Code `python run.py` depuis une copie configurée avec l'archive TWIN épinglée, aucun accès à la réserve.
