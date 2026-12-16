# J+1 — Les premiers retours à une ancre mobile ne battent pas TWIN

| BA directionnelle | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Déplacement signé | **57,765 %** | 51,751 % |
| Nombre de retours | 55,013 % | 51,244 % |
| Deux fragments en ordre | 53,683 % | 51,511 % |
| Mêmes fragments sans ordre | 53,058 % | 53,396 % |

731 cibles, 1 075 jours d’amorce et 180 jours de mémoire. À minuit, 263/271 journées ont au moins un retour achevé, 157/183 en ont deux ou plus. 348/344 se terminent avec une excursion engagée et non fermée ; elle n’est pas donnée au décodeur comme fragment clos. L’ordre modifie le token sur 58/65 journées et accroît le vocabulaire effectif de 55/54 à 74/75 états, à information brute identique. Ce surcroît ne se traduit pas par une meilleure précision causale. En 2021, l’ordre perd 4,186 points contre TWIN [−6,676 ; −1,523], 28 réparations et 43 dégradations ; simple témoin sans ordre moins mauvais. Aucun des bras n’est promu.

La règle remet l’ancre à la clôture où le franchissement est observé, non à une interpolation future. Journal de préfixe et mutation de future réponse vérifiés ; horloge UTC et trous rejetés au précontrôle. Rejeu CPU un fil : `python check.py parent.py loader.py`, [parent](../20261215_d1_minute_ordinal_displacement_conflict/check.py) `df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b`, chargeur `10c6180e85ec6d893f128f902da9568d4825835b`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
