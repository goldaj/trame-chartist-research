# Qualification H.10 : indices du dollar, dates d'édition et révisions

## Question

Avant d'utiliser Broad, AFE et EME dans un token monde BTC, peut-on considérer la date portée par le chemin d'une archive comme date de disponibilité de tous les chiffres qu'elle contient ? Contrôle documentaire uniquement, aucune série continue téléchargée, aucun calcul de marché et aucune réserve.

## Sources officielles

- [A propos de H.10](https://www.federalreserve.gov/releases/h10/About.HTM) : publication groupée des observations de la semaine précédente, selon l'horaire annoncé lundi 16 h 15 Eastern, jour ouvrable suivant si férié. Pas d'horodatage indépendant du premier reçu. L'observation quotidienne ne doit pas être interpolée comme si elle était publiée ce jour-là.
- [Disclaimer](https://www.federalreserve.gov/disclaimer.htm) : les documents propres au Board sont dans le domaine public sauf indication contraire ; les éléments tiers conservent leurs droits. Conserver attribution, ne pas utiliser de données tierces non qualifiées. Aucune valeur brute republiée ici.
- [Q&A méthodologie](https://www.federalreserve.gov/releases/h10/h10_technical_qa.htm) et [note du 15 janvier 2019](https://www.federalreserve.gov/econres/notes/feds-notes/revisions-to-the-federal-reserve-dollar-indexes-20190115.html) : 4 février 2019, nouvelle pondération/composition incluant services ; 24 juin 2019, changement de base des trois indices journaliers par multiplicateurs positifs. Une transformation multiplicative uniforme préserve l'ordre des valeurs et le signe des variations avant arrondi, pas la comparabilité des niveaux si on mélange deux bases. La réforme de composition n'est pas une simple mise à l'échelle.
- [Annonce des corrections H.10](https://www.federalreserve.gov/feeds/h10.html) datée 30 janvier 2020 : corrections Broad/EME pour 2–3, 6–10, 13–17 janvier. Les deux indices ont donc au moins 12 dates signalées comme corrigées (24 cellules); la source ne fournit pas dans ce contrôle les valeurs originales.

## Échantillon d'archives

| Chemin | Date visible dans document | Contrôle de version |
|---|---|---|
| [20190624](https://www.federalreserve.gov/releases/h10/20190624/) | 24/06/2019 | semaine 17–21 juin ; date de changement de base annoncée |
| [20190701](https://www.federalreserve.gov/releases/h10/20190701/) | 01/07/2019 | semaine 24–28 juin ; Broad/AFE/EME présents |
| [20200106](https://www.federalreserve.gov/releases/h10/20200106/) | **30/01/2020** | correction explicite de Broad et EME des 2–3 janvier ; le chemin indique l'ancienne édition |
| [20200113](https://www.federalreserve.gov/releases/h10/20200113/) | **30/01/2020** | correction explicite de Broad et EME des 6–10 janvier ; chemin non probant |
| [20200121](https://www.federalreserve.gov/releases/h10/20200121/) | inaccessible lors du contrôle | aucune valeur imputée ni date déduite |
| [20210104](https://www.federalreserve.gov/releases/h10/20210104/) | 04/01/2021 | 28–31 décembre, jour férié sans observation |
| [20211227](https://www.federalreserve.gov/releases/h10/20211227/) | 27/12/2021 | 20–23 décembre, jour férié sans observation |

Six pages lisibles sur sept ; **deux archives dont le nom contient une date antérieure à la date d'édition affichée**. Le risque est concret, pas seulement théorique : dater les corrections selon le chemin les avancerait de 24 et 17 jours respectivement. Aucune valeur de la version initiale n'a été retrouvée dans ces deux pages, ni heure de premier reçu certifiée. Les pages actuelles consultées pour la documentation méthodologique ont fourni des métadonnées et parfois des observations plus récentes ; aucune de ces valeurs n'est sélectionnée, enregistrée comme jeu de données ni utilisée.

## Décision de qualification

Pas de jointure BTC, pas de fit. Une série actuelle de DDP/FRED n'est pas un historique point-in-time par défaut. Pour reprendre : reconstituer les éditions initiales avec leurs dates et versions, traiter les correctifs à leur date réellement publiée et séparer les bases/méthodes. À défaut rester dans un diagnostic rétrospectif explicitement distinct. Un horodatage fabricant ne dispense pas de contrôler une révision ; conserver les dates fériées comme absence, et non zéro. Ce contrôle ne prouve pas l'absence de signal du dollar.
