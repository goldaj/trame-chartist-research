# Spectre de signes aux horizons rétrospectifs J+1

48 ajustements / évaluations, 256 fixtures, deux replays JS identiques. CSV D1 Bitstamp épinglé, empreinte vérifiée, 2012–21 seulement. [Protocole avant résultat](PROTOCOL.md), [code](run.js), [agrégats](metrics.json).

| DEV | Jours | LAST | BAG | RANK | TURN | RUN | JOINT | ROT | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44,059 | 56,571 | 54,246 | 55,842 | 53,995 | 50,741 | 54,281 | 47,168 |
| 2016 | 366 | 53,068 | 55,256 | 47,903 | 48,498 | 44,771 | 47,894 | 43,947 | 52,454 |
| 2017 | 365 | 46,597 | 49,180 | 48,951 | 50,792 | 48,410 | 48,613 | 48,674 | 50,181 |
| 2018 | 365 | 55,632 | 50,620 | 54,556 | 51,173 | 47,420 | 51,310 | 53,244 | 49,649 |
| 2019 | 365 | 51,005 | 50,506 | 57,937 | 57,288 | 56,324 | 56,641 | 57,155 | 52,039 |
| 2020–21 | 731 | 57,362 | 53,069 | 54,126 | 50,513 | 53,847 | 52,422 | 53,590 | 49,364 |

La somme des huit signes nets est exactement le rang de la clôture courante parmi les huit anciennes (comptage strict inférieur, égalités conservées). Le témoin ROT préserve le rang et le dernier signe, mais change l'ordre des horizons intérieurs. JOINT diffère de ROT sur 348/731 origines récentes (champ `joint_vs_rev` du fichier, nom hérité, ici rotation) et du retard sur 608. Le champ d'ordre porte donc de l'information distincte du rang, mais pas de gain directionnel : JOINT52,422 % contre LAST57,362 %, 179 réparations et 207 dégradations, borne −9,867 points. ROT53,590 % nominalement meilleur. RANK57,937 % en 2019 contre LAST51,005 (borne +1,567), mais pas de borne positive vs ROT et 2020/21 seulement54,126 %. Pas de transport. NLL améliorée par le simple ROT récent sans amélioration du signe.

Les huit horizons ne sont pas huit labels, mais huit descriptions du même passé au même instant. Aucun horizon futur n'est évalué, la cible unique reste J+1. Aucun TWIN apparié, DEV réutilisés ; ne pas retuner. Pas de prix brut, poids ni prédiction individuelle publiée. Réserve fermée.
