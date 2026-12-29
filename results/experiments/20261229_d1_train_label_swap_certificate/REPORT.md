# Certifier la stabilité aux échanges d'étiquettes TRAIN · J+1

Préenregistrement 68260791025e71fdbefc49205a1c9969444053e0. [Protocole](PROTOCOL.md), [pilote têtes](../20261229_d1_ordered_excursion_extrema/REPORT.md). Les labels ne sont pas modifiés dans l'estimation : le certificat examine ce qui pourrait changer à marges de classes fixes. Les bornes exactes de D découlent du fait qu'une paire échangée peut transférer au plus une observation de classe 1 à 0 (ou vice versa) dans la cellule. Le nombre de transferts imposé par le budget est tronqué à la quantité réellement disponible des deux côtés. L'égalité D=0 prédit 0. Certificat n'est ni confiance statistique ni hypothèse sur une fraude de marché.

492 scores, 60/60 BA fixes exacts, 19 683 fixtures de l'excursion, 4 704 fixtures de swap, 116 préfixes. Premier passage 10,223 s, les 432 BA routeurs restent identiques après ajout des compteurs de réparation par classe (sortie prévue au protocole) ; deux replays finaux identiques 10,168 et 9,998 s. Source limitée aux lignes 1–3654, FNV et dates vérifiées. `node run.js <CSV figé>`.

| Fenêtre | LAST | Meilleur CERT1/2 (descriptif) | BA | Borne vs LAST |
|---|---:|---|---:|---:|
| 2015 | 44,059 | COUNT8/CERT1 | 55,258 | 4,434 pp |
| 2016 | 46,932 | COUNT8/CERT1 | 51,035 | -0,290 pp |
| 2017 | 53,403 | E-ROT/CERT1 | 54,541 | -2,686 pp |
| 2018 | 55,632 | COUNT8/CERT1 | 53,498 | -5,520 pp |
| 2019 | 48,995 | E-ABS/CERT1 | 56,039 | 1,145 pp |
| 2020–21 | 57,362 | E/CERT1 | 54,346 | -5,898 pp |

**Capacité vraie du filtre** : 78/108 CERT exact donneur (aucune bascule de décision vs donneur), 30 actifs, 18 bornes positives vs LAST sur des fenêtres anciennes, mais 0/108 strictement positifs simultanément contre LAST, donneur, SUPPORT, LAG et INVERSE. Le témoin support a le même nombre de codes retenus sur TRAIN, pas le même support DEV ; ne pas dire appariement par date.

- 2020–21 E-LAG7 CERT1/2 53,237 % vs donneur 48,445 %, 123R/71D, borne +1,932 pp, mais 107R/117D vs LAST 57,362, borne −7,109. Les réparations par classe vs donneur (0,123) et dommages (71,0) montrent un filtre asymétrique. 224 désaccords activés, 194 rejetés, vs SUPPORT418 et LAG312. Les trois codes certifiés diffèrent du masque de support sur 333 origines. Gain contre un donneur faible, non un gain prédictif robuste.
- E-ROT CERT1 51,257 % vs 47,862 %, 82R/46D, borne +1,510 ; mais vs LAST borne −8,923. CERT2=SUPPORT2 (aucune bascule). E+NET CERT1/2 53,362 vs 52,860 ; 18 bascules, borne −0,424 vs donneur. 2019 E-ABS CERT1/2 restent exactement le donneur 56,039, sans sélection de nouveaux cas.
- Le récent meilleur certificat E/E-REVERSE 54,346 % est le donneur d'origine ; 246 désaccords activés et aucun rejet. COUNT8 CERT1/2 53,069 %, cinq bascules vs donneur (3R2D, borne −0,397).
- Aucun seuil fiable ni transport. Ne pas augmenter le budget de swaps en regardant les résultats ; la robustesse au changement d'étiquettes TRAIN ne garantit pas la relation avec la cible prochaine. Aucun 60 % confirmé, réserve 2022–26 fermée, TWIN non reproduit sur les origines exactes.

[Mesures](metrics.json), agrégats, détails des classes et masques, sans prix ni sortie individuelle ni poids publiés.
