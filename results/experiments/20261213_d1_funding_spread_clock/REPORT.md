# J+1 — L’ordre du spread de financement ne dépasse pas TWIN

[Protocole avant calcul](PROTOCOL.md) · [Contrôle horloge](PREFLIGHT.md) · [Code](run.py) · [Mesures](metrics.json)

| Bras, mêmes 365 jours de 2021 | BA | Brier | Réparées / dégradées vs TWIN |
|---|---:|---:|---:|
| TWIN | **55,698 %** | **0,249911** | — |
| Marge, moyenne et dispersion du spread | 53,715 % | 0,251720 | 31 / 37 |
| + ordre réel du spread | 54,825 % | 0,251267 | 40 / 42 |
| + ordre permuté à histogramme identique | 53,996 % | 0,251840 | 31 / 36 |

Le vrai contraste récent–ancien dépasse le profil seul de **+1,110 point**, mais l’intervalle descriptif apparié à 28 jours **[−2,466 ; +4,736]** contient zéro. L’écart au témoin **permuté** est +0,829 point, IC **[−2,504 ; +4,347]** ; écart au repère **−0,873 point**. Sous le même contraste, le Brier recule aussi par rapport à TWIN. Aucun élément ne justifie de promouvoir ce découpage ni d’optimiser a posteriori le choix des règlements.

365/365 origines couvertes et 363 jours TRAIN en 2020. Les 2 193 paires ont des timestamps de règlement identiques à la milliseconde entre sources ; seuls les six derniers règlements huit heures admissibles sont retenus, avec disponibilité gardée à +2 h sur le timbre exact. Synchronisation de l’archive, **pas preuve de réception en direct**. Précontrôle UTC sur trois marqueurs, deux replays concordants. Rejouer : `OPENBLAS_NUM_THREADS=1 python run.py ARCHIVE_LOCALE_TWIN DOSSIER_BTC_ZIP DOSSIER_ETH_ZIP`. Aucun prix, poids, prévision par cas ni observation de réserve publiée.
