# Retour causal du label sur le panier top3 — D1

**Verdict : non promu.** [Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/tree/923f7cb4762967d77069c6e183ce972b98b3a197/results/experiments/20261230_d1_extreme_basket_online_feedback). Le mécanisme proposé par Jason (noter la prédiction, puis réutiliser la vraie réponse pour la suivante) est appliqué strictement ; l'actualisation peut réparer une partie des erreurs du gel propre, mais ne dépasse pas le témoin local LAST de manière robuste. 120 scores nouveaux, 72 rejeux exacts de [l'expérience parent](../20261230_d1_extreme_basket_turnover/REPORT.md), parité BA 72/72. Réserve fermée.

## Dernière fenêtre, 2020–21 (731 jours)

| Règle | Mode | BA % | Borne gain gel propre pp | Borne gain LAST pp | Borne gain COUNT8 pp | R/D vs gel | Support |
|---|---|---:|---:|---:|---:|---:|---:|
| LAST | FROZEN-TC | 57,362 | 0,000 | 0,000 | 1,056 | 0/0 | 731 |
| COUNT8 | FROZEN-TC | 53,069 | 0,000 | -7,757 | -0,397 | 0/0 | 731 |
| PAIR | FROZEN-TC | 54,114 | 0,000 | -7,249 | -2,561 | 0/0 | 731 |
| MODE | FROZEN-TC | 52,689 | 0,000 | -8,236 | -4,037 | 0/0 | 731 |
| JOINT | FROZEN-TC | 50,296 | 0,000 | -11,189 | -6,466 | 0/0 | 731 |
| LAST | EXPAND | 57,362 | 0,000 | 0,000 | 1,056 | 0/0 | 731 |
| COUNT8 | EXPAND | 53,069 | 0,000 | -7,757 | -0,397 | 0/0 | 731 |
| PAIR | EXPAND | 54,876 | -1,717 | -5,023 | -1,232 | 73/56 | 731 |
| MODE | EXPAND | 53,375 | -1,581 | -6,296 | -2,875 | 70/54 | 731 |
| JOINT | EXPAND | 51,629 | -1,183 | -8,764 | -4,559 | 81/62 | 731 |
| LAST | ROLL180 | 57,362 | 0,000 | 0,000 | 1,056 | 0/0 | 731 |
| COUNT8 | ROLL180 | 51,953 | -5,021 | -8,464 | -4,880 | 163/167 | 731 |
| PAIR | ROLL180 | 52,591 | -5,878 | -6,975 | -3,629 | 140/149 | 633 |
| MODE | ROLL180 | 53,599 | -2,679 | -5,734 | -2,782 | 146/129 | 655 |
| JOINT | ROLL180 | 56,458 | 2,099 | -2,091 | 0,283 | 195/144 | 388 |
| LAST | DELAY7 | 57,362 | 0,000 | 0,000 | 1,056 | 0/0 | 731 |
| COUNT8 | DELAY7 | 51,347 | -5,506 | -8,885 | -5,478 | 157/167 | 731 |
| PAIR | DELAY7 | 54,469 | -3,812 | -5,114 | -2,110 | 147/143 | 633 |
| MODE | DELAY7 | 53,023 | -2,869 | -6,492 | -3,408 | 142/129 | 650 |
| JOINT | DELAY7 | 55,554 | 1,035 | -3,386 | -0,789 | 190/146 | 383 |

**JOINT ROLL180** 56,458 % contre 50,296 % gel propre, borne +2,099 pp ; 195 réparations/144 dommages (classe 0 78R/88D, classe 1 117R/56D), mais seulement 388 origines avec soutien, repli causal LAST sur les autres. Borne contre COUNT8 +0,283 pp ; contre LAST 57,362 %, −2,091 pp. DELAY7 JOINT améliore aussi son gel, sans dépasser les témoins. PAIR EXPAND monte légèrement à 54,876 % avec 73R/56D, borne −1,717 pp contre son gel et −5,023 pp contre LAST. LAST est lui-même inchangé dans les quatre modes récents.

## Transport des six fenêtres

| Année | LAST gel | PAIR gel/EXPAND/ROLL180/DELAY7 | MODE gel/EXPAND/ROLL180/DELAY7 | JOINT gel/EXPAND/ROLL180/DELAY7 |
|---|---:|---:|---:|---:|
| 2015 | 44,059 | 49,041 / 50,756 / 54,927 / 56,556 | 48,293 / 49,492 / 51,205 / 54,529 | 49,639 / 49,908 / 55,343 / 55,593 |
| 2016 | 46,932 | 49,441 / 49,441 / 51,035 / 50,952 | 49,542 / 49,386 / 50,110 / 51,548 | 48,590 / 48,654 / 52,894 / 53,617 |
| 2017 | 46,597 | 47,750 / 48,395 / 51,250 / 52,033 | 51,188 / 50,282 / 49,377 / 52,203 | 50,500 / 50,791 / 50,682 / 52,156 |
| 2018 | 44,368 | 55,142 / 53,697 / 51,246 / 52,912 | 50,916 / 52,454 / 45,164 / 48,743 | 52,223 / 52,807 / 49,592 / 51,774 |
| 2019 | 51,005 | 47,650 / 49,908 / 49,509 / 48,129 | 54,529 / 56,787 / 53,082 / 52,018 | 50,923 / 54,261 / 50,554 / 49,408 |
| 2020–21 | 57,362 | 54,114 / 54,876 / 52,591 / 54,469 | 52,689 / 53,375 / 53,599 / 53,023 | 50,296 / 51,629 / 56,458 / 55,554 |

Sur 90 actualisations (hors FROZEN-TC), 9 améliorent le gel propre par une borne positive. Seule MODE EXPAND 2019 est positive contre LAST et COUNT8 (56,787 %, borne 0,494/2,107 pp), mais pas contre son gel propre (borne -0,302 pp) ; **0/90 franchit les trois comparaisons**. 0/120 BA ≥60 %, maximum 57,362 % (2020, LAST FROZEN-TC). Dernière période sous LAST ; ne pas retenir après examen. CUT H1 55,308 % et TWIN J1 56,317 % descriptifs, vecteurs exacts non appariés.

## Contrôles de causalité et répétabilité

Préfixe de CSV D1 3654 lignes, FNV 8bc16902c74ab2e0, aucune observation 2022–26. 19 683 fixtures ternaires et 9 rotations, 116 préfixes recalculés. 120 coupes de route, modification des labels **courant et futurs** identique à la route tronquée pour l'ensemble des six fenêtres et quatre modes. Chaque mise à jour est faite avant la prochaine décision, après résolution de l'étiquette précédente. DELAY7 exclut les six dernières informations closes. Repli LAST propre au mode et même budget de lissage ; 1000 blocs bootstrap circulaires de 30 jours. Deux exécutions V8 distinctes identiques : 15.008s et 14.842s, FNV-1a 64 `ebe4d4dd4780071d` sur JSON agrégé sans LF terminal. Exécution initiale interrompue par réinitialisation de l'environnement, aucun résultat retenu ; deux reprises réalisées à partir du code déjà gelé. Une CPU, max60s ; `node run.js <CSV-préfixe-2012-2021>`. Aucun prix, poids, prévision individuelle, accès au compte ou conclusion de placement. Résultat négatif ; ne pas retuner cette famille.
