# D1 : suivre la moitié calme ne répare pas les jours de désaccord

Sur 362 jours cibles appariés, TWIN **55,853 %** de précision équilibrée. Deux tranches de 11 rendements horaires du même jour source sont opposées avec variances distinctes sur **186 jours (51,38 %)**. Le résultat suppose les prix clôturés, pas de signal fondé sur la conclusion du jour cible.

| Direction retenue sur le même masque | Précision équilibrée locale | Réparations / dommages | Globale avec TWIN en repli |
|---|---:|---:|---:|
| Tranche calme | 49,792 % | 31 / 53 | 53,326 % |
| Tranche volatile | 54,803 % | 49 / 53 | 54,351 % |
| Première tranche | 50,916 % | 32 / 50 | 53,563 % |
| Rendement entier sur 23 h | 50,354 % | 49 / 69 | 53,444 % |

Même en ne gardant que les réparations connues après coup, la tranche calme plafonne à **56,216 %** sur les 1 826 jours du repère (TWIN 54,521 %), et la tranche volatile à **57,266 %**. Rien ne justifie de présumer que le mouvement calme est plus informatif que le mouvement violent dans ce réglage.

Précontrôle UTC (3 fixtures) passé. 1/363 contextes rejeté faute de clôture source d'ouverture dans l’archive 2021 ; aucun remplissage. Les deux tranches omettent volontairement le pas médian et la dernière heure du jour source. Horloge de disponibilité : dernière clôture à 23 h UTC, origine à minuit UTC. Rejeu `python replay.py ARCHIVE_1MIN_2021 TWIN.npz` avec NumPy ; empreintes dans le script. Aucun fit, résultat exploratoire sans intervalle confirmatoire, aucune consultation de la réserve.
