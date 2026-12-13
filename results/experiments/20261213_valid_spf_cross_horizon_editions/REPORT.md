# SPF glissant : le gain journalier ne se répète ni par année ni à H+1

Sur les **mêmes 17 éditions**, aux 168 h / 7 j déjà testés, la variation glissante du risque de baisse SPF fait **55,367 % contre 55,714 % CUT** (−0,347 point sur 43 800 origines) et **54,648 % contre 54,521 % TWIN** (+0,127 point sur 1 826 origines). L'intervention porte sur 2 856 heures / 119 jours.

- **2 éditions** aident les deux horizons, 7 nuisent aux deux, 1 aide seulement H+1 et 7 seulement J+1.
- Le delta horaire est négatif dans les cinq années. Le delta journalier est positif seulement en 2017 (+0,297 point pondéré sur la cohorte complète) ; les quatre autres années totalisent −0,169 point. 2019 est presque à zéro (−0,00018 point).
- Les trois plus grosses contributions absolues représentent 37,75 % de leur somme en H+1 et 41,47 % en J+1.

Ces sous-totaux gardent les poids de classes globaux et sont additifs ; ils ne sont pas des scores annuels. Ce sont deux cibles liées aux mêmes dates, pas deux réplications, et il ne s'agit pas d'une attribution causale à SPF. Pas de nouvelle fenêtre, ni de fit, ni de lecture de la réserve. Conserver comme diagnostic de concentration, sans promouvoir le signal.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json) · [Registre des éditions SPF](../20261213_world_spf_recess_2017_2021_register/register.json). Deux exécutions identiques : `python run.py <CUT.npz> <TWIN.npz> <register.json>`.
