# Attention Bitcoin : horodatage des archives Wikimedia

Qualification de source uniquement. Un signal de demande d'information est distinct de la microstructure Bitstamp et des séries de prix. Mais le lot horaire Wikimedia n'est pas exploitable à l'heure inscrite dans son nom. La [documentation publique de Wikimedia](https://wikitech.wikimedia.org/wiki/Data_Platform/Data_Lake/Traffic/Pageviews#Availability) indique que cette heure est la **fin de la collecte**, pas l'arrivée du fichier. Ne pas utiliser les tables internes.

## Contrôle de l'index

Lire dans deux répertoires publics les 24 noms portant la date choisie et la colonne affichée de modification. Soustraire l'heure de fin encodée par le nom, en respectant le changement de jour. Les chiffres ci-dessous supposent que l'index est affiché en UTC ; cette colonne n'est pas un journal de première disponibilité et sa résolution est une minute. Les deux dates illustrent un risque, sans extrapolation statistique ni tentative de choisir une variante sur la direction BTC.

| Date des fichiers | Nombre | Min / médiane / max (min) | Affichage > fin+1 h | Affichage > fin+2 h |
|---|---:|---:|---:|---:|
| [6 février 2018](https://dumps.wikimedia.org/other/pageviews/2018/2018-02/) | 24 | 60 / 77,5 / 143 | 23 | 2 |
| [1er décembre 2021](https://dumps.wikimedia.org/other/pageviews/2021/2021-12/) | 24 | 36 / 43 / 80 | 5 | 0 |

Un retard fixe de deux heures n'est même pas postérieur à tous les horodatages visibles de cet échantillon. L'avance ou le retard exact à la première mise en ligne ne peut pas être déduit d'un fichier susceptible d'avoir été remplacé. L'[API journalière](https://doc.wikimedia.org/generated-data-platform/aqs/analytics-api/concepts/page-views.html) constitue un canal différent : réponse actuelle pour une date passée et première réponse en 2020/21 ne sont pas équivalentes. Rien ne prouve non plus que l’historique d'un titre redirigé représente la même page dans le temps.

## Candidat conditionnel

Si des horodatages contemporains ou une archive de disponibilité deviennent suffisants, commencer à J+1, comparer le volume de consultations de Bitcoin à celui de titres témoins préfixés, puis à une mesure statique d'attention. Geler les titres, langues, agents, accès et la liste des redirections admissibles sur TRAIN. Contrôler explicitement jours de semaine, variations de trafic global et réaction au prix déjà connue à l'origine. Observer le compteur à sa livraison et jamais à l'heure de fin du lot. Aucun fichier de valeurs n'a été extrait dans ce contrôle, aucun modèle ajusté et aucune réserve consultée.
