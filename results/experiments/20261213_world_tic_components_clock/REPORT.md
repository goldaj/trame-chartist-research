# WORLD · Le flux transfrontalier TIC n’est pas le flux d’achat de titres

Qualification sur quatre éditions mensuelles d'origine, pour juillet à octobre 2021. Lire les chiffres contemporains dans les communiqués du Trésor, sans joindre données révisées ni importer les éditions postérieures à 2021. Hypothèse structurelle : le total TIC mélange des flux différents et peut donner au token un sens contraire à celui du composant titres. Contrôle : total reconstitué par long terme ajusté + court terme/engagements de garde + engagements bancaires nets, à l'arrondi des chiffres publiés.

| Mois de référence | Édition et délai depuis fin de mois | TIC total | Long terme non ajusté | Long terme ajusté | Court terme / garde | Banques |
|---|---|---:|---:|---:|---:|---:|
| Juillet | [16 sept.](https://home.treasury.gov/news/press-releases/jy0360) · 47 j | +126,0 | +2,0 | −68,0 | +1,7 | +192,3 |
| Août | [18 oct.](https://home.treasury.gov/news/press-releases/jy0414) · 48 j | +91,0 | +79,3 | +60,9 | +44,6 | −14,5 |
| Septembre | [16 nov.](https://home.treasury.gov/news/press-releases/jy0489) · 47 j | −26,8 | +26,3 | −1,8 | −43,1 | +18,1 |
| Octobre | [15 déc.](https://home.treasury.gov/news/press-releases/jy0537) · 45 j | +143,0 | +7,1 | −22,2 | +55,3 | +109,9 |

Montants en milliards USD. Les quatre identités se lisent directement : par exemple en octobre, `−22,2 + 55,3 + 109,9 = 143,0`. L’ajustement change le signe de la composante long terme **3/4** fois. Le TIC total et le long terme ajusté ont des signes opposés **2/4** fois. Ne pas traiter les trois composantes et leur somme comme quatre signaux indépendants ; ne pas confondre les flux d'opérations avec les stocks de titres (le communiqué de septembre distingue explicitement une révision des stocks de juin des transactions courantes).

**Disponibilité.** La [règle du Trésor](https://home.treasury.gov/data/treasury-international-capital-tic-system/release-dates-of-tic-data/) est 16 h à New York, soit 20 h UTC les 16 septembre et 18 octobre, puis 21 h UTC les 16 novembre et 15 décembre. Pour un pilote H+1 sans trace de réception : première origine entière strictement suivante, soit 21 h/22 h UTC ; pour J+1 : minuit UTC suivant. Ne jamais joindre sur le mois ou la fin de mois : l'avance artificielle irait de 45 à 48 jours. Ce sont des heures de publication annoncées par la source, pas des journaux de réception.

**Décision.** Si l'archive est étendue : comparer sur le même support édition d'époque (i) total, (ii) composantes séparées, (iii) témoin âge/calendrier, puis une version retardée. Quatre éditions, aucune prédiction BTC ni conclusion économique sur le sens des signes. La séparation stock/flux et l'ajustement sont des préconditions de lecture, pas un signal validé.
