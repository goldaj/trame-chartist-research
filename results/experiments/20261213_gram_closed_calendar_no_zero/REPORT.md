# GRAM — un zéro imputé peut sélectionner le mauvais dialecte

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json) · [Contre-exemple de calendrier BCE/Fed](../20261213_world_ecb_july4_cross_archive/REPORT.md)

**243 flux et dix calendriers par flux**, 7 290 décisions sur les **vraies dates de publication**, jamais sur des dates ajoutées artificiellement. Deux vrais signes précédents égaux arment la continuité ; sinon la rupture.

| Cas synthétique | Choix changés par remplacement de la date vide par zéro |
|---|---:|
| Un seul trou | 648/2 916 (22,22 %) |
| Deux trous | 1 620/4 374 (37,04 %) |
| Ensemble | 2 268/7 290 (31,11 %) |
| Les deux vrais signes précédents sont non nuls | 1 134/3 240 (35,00 %) |

Par exemple, deux hausses déjà publiées arment la continuité ; un zéro fictif intercalé avant la prochaine publication la transforme en rupture. Le zéro *vraiment observé* reste un signe valide, tandis qu'un jour fermé fait vieillir le dernier signal sans ajouter de lettre. Une archive dont la date de publication est inconnue n'est pas non plus un jour fermé ; conserver un état d'incertitude séparé. Ce test n’est ni une mesure de marché ni une estimation de la fréquence réelle des trous. Deux replays exacts. Aucun score BTC ni réserve.