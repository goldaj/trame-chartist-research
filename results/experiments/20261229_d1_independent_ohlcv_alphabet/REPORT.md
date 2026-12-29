# J+1 · Les nouveaux alphabets OHLCV ouvrent des réparations mais ne savent pas les sélectionner

[Protocole avant score](PROTOCOL.md) · [Code](run.js) · [Mesures](metrics.json). 54 évaluations prédictives, 18 diagnostics oracle, 2 rejeux identiques, 9 fixtures et 116 contrôles de préfixe. Données Bitstamp D1 2012–21 seulement, FNV64 vérifiée; aucune donnée réservée. Chaque fit précède la fenêtre TEST. BA (%).

| TEST | n | LAST | COUNT | RANGE | VOLUME | LOC | RV | RLOC | COMB | ROT | Oracle COUNT | Oracle OHLCV | Oracle union | Réparations inédites |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44,059 | 56,571 | 48,066 | 50,011 | 46,051 | 49,244 | 48,727 | 48,663 | 49,145 | 84,343 | 83,763 | 95,114 | 40 |
| 2016 | 366 | 46,932 | 55,256 | 51,190 | 52,976 | 48,104 | 50,952 | 47,445 | 51,026 | 46,822 | 81,960 | 85,943 | 94,322 | 45 |
| 2017 | 365 | 46,597 | 49,180 | 49,053 | 47,338 | 48,712 | 47,107 | 48,674 | 48,074 | 53,433 | 68,883 | 87,758 | 91,998 | 84 |
| 2018 | 365 | 44,368 | 50,620 | 54,974 | 52,790 | 53,619 | 54,535 | 53,097 | 54,040 | 52,137 | 82,012 | 95,531 | 98,324 | 59 |
| 2019 | 365 | 51,005 | 50,506 | 52,515 | 54,714 | 53,710 | 53,133 | 53,746 | 51,785 | 49,376 | 64,667 | 87,219 | 88,864 | 88 |
| 2020–2021 | 731 | 57,362 | 53,069 | 50,823 | 52,354 | 53,781 | 52,407 | 51,362 | 52,064 | 51,430 | 70,700 | 88,807 | 91,240 | 151 |

Sur 2020–21, **151 erreurs inédites** par rapport au couple LAST+COUNT (315 erreurs LAST), plafond union 91,240 % au lieu de 70,700 %. Cette couverture n'est pas une prédiction : elle connaît toutes les réponses et ne dégrade jamais LAST. L'ajout LOC a la BA récente la moins faible (53,781 %), mais reste derrière 57,362 %, 75 réparations et 116 dégâts ; borne appariée −6,243 points. La moyenne COMB 52,064 % reste en retrait de LAST et du meilleur expert; ROT 51,430 %. RANGE 2018 54,974 % contre44,368 %, borne +5,864 pp, ne transporte pas. Les cinq alphabets ne sont pas prouvés statistiquement indépendants; ils emploient des observations différentes du mot de signes. Aucun candidat promu, aucun 60 % confirmé. Prochaine expérience distincte : isoler les contextes de désaccord transportables, avec masque de sélection défini hors TEST, puis mesurer réparations inédites et dégâts sur le même support. Ne pas traiter les 151 erreurs comme une réserve garantie.

Rejouer `node run.js chemin_du_csv_autorisé`; le code rejette toute longueur ou empreinte différente et ne publie que des agrégats.
