# Paire d'excursions extrêmes J+1

[Protocole préalable](PROTOCOL.md), commit `9f3690262386ff3788bb8031c1415845e5c90394`. 48 ajustements, 256 fixtures, deux sorties identiques. Même cible BTC/USD, CSV Bitstamp pré-2022 et dates communes.

| TEST | LAST | RANGE | DOM | ORDER | REL | JOINT | REV | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 (365) | 44,059 % | 48,693 % | 49,823 % | 52,404 % | 44,059 % | 56,042 % | 46,615 % | 55,408 % |
| 2016–2016 (366) | 53,068 % | 49,551 % | 49,661 % | 45,870 % | 53,068 % | 48,095 % | 46,694 % | 51,026 % |
| 2017–2017 (365) | 46,597 % | 47,802 % | 47,862 % | 52,130 % | 46,597 % | 50,210 % | 49,396 % | 52,390 % |
| 2018–2018 (365) | 55,632 % | 48,338 % | 51,051 % | 49,317 % | 55,632 % | 50,604 % | 50,587 % | 50,308 % |
| 2019–2019 (365) | 51,005 % | 50,296 % | 52,290 % | 54,841 % | 51,005 % | 55,262 % | 56,225 % | 50,308 % |
| 2020–2021 (731) | 57,362 % | 53,200 % | 51,892 % | 55,346 % | 57,362 % | 52,441 % | 52,259 % | 53,721 % |

**Pas de transport.** JOINT 2015 56,042 % contre LAST 44,059 % (borne descriptive +5,045 pp), mais pas mieux que LAG de façon établie (borne −2,760 pp) ; 2020/21 52,441 % contre LAST 57,362 %, borne −8,866 pp. JOINT modifie 320 décisions sur les 731 dates récentes, le symbole diffère sur 309/731 de REV et 218/731 de LAG. ORDER 2019 a borne +0,172 pp contre LAST, puis 55,346 % récent contre 57,362 %. Aucun nouveau candidat.

**Découverte structurelle imprévue (pas un signal) :** REL est constant dans les 256 fixtures et ses directions reproduisent exactement LAST dans les six fenêtres. Avec la règle lexicographique annoncée, deux excursions maximales non vides ne peuvent être strictement disjointes. Preuve : supposons hausse maximale [i,j] et baisse maximale [k,l] avec j<k. Si w[k]>w[j], i→k accroît la hausse maximale ; si w[k]<w[j], j→l accroît la baisse maximale ; si égalité, j→l égale la baisse et possède un départ plus ancien que k, contredisant le choix lexicographique. Le cas baisse puis hausse est symétrique par réflexion verticale. Avec excursion vide, REL=1 par définition. Donc aucun état REL=0/2 vraiment possible sur des clôtures exactes. Deux champs redondants ne deviennent pas du signal par enrichissement d'alphabet ; ici le décodeur LAST reste identique. Ce raisonnement ne concerne pas les variantes non maximales ni les trajectoires intrabougies.

[Code](run.js) et [agrégats](metrics.json), deux exécutions identiques sur le CSV tronqué vérifié par FNV-1a. Les dates historiques ont déjà été explorées, aucun résultat indépendant, TWIN gelé non apparié. Réserve fermée, pas de prix, de poids ajusté, de cas individuel ni d'ordre.
