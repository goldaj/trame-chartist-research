# D1-611 CODECOSTDIALECT — choisir un code par son coût en bits

[Protocole](PROTOCOL.md) gelé avant l'essai (5a4d0c20c218027ce222d4c9e8e1ba6719ee65ce). Sur 72 heures antérieures à la fenêtre actuelle, apprendre deux codes lissés pour les signes ternaires des corps : fréquences simples, ou transition depuis le signe précédent. Les huit heures suivantes servent à choisir le code dont le coût cumulé est le plus faible (égalité : fréquence globale). Le choix et les deux tables restent gelés sur les huit dernières lettres ; l’état précédent peut être lu avant chaque lettre. Le token donne quatre statistiques de coût et de biais du code calculées sur le suffixe **déjà clos** à l’origine du test BTC J+1. 737 des 1 706 fenêtres ajustables choisissent le code de transition.

| Test de la prochaine lettre H1 (13 648 lettres) | Bits/lettre (plus bas = mieux) | Lettre exacte |
|---|---:|---:|
| cross | 1,4316 | 45,27 % |
| global_code | 1,4211 | 44,42 % |
| opposite | 1,4337 | 45,64 % |
| transition | 1,4442 | 46,49 % |

Le code de transition prédit plus souvent le signe le plus probable, mais pénalise davantage ses erreurs : **46,49 %** d’exacts et **1,4442 bits** contre **44,42 %** et **1,4211 bits** pour les fréquences simples. Le choix au préfixe reste entre les deux sur les deux mesures.

| Test direction BTC J+1 | BA | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| base | 54,521 % | 0,247736 | 0 / 0 |
| cross | 54,402 % | 0,247218 | 135 / 135 |
| global | 54,411 % | 0,247270 | 133 / 131 |
| margins | 53,597 % | 0,247772 | 71 / 87 |
| opposite | 53,072 % | 0,247650 | 118 / 141 |
| transition | 53,080 % | 0,247608 | 123 / 147 |

**Pas de gain sur la direction.** Le choix dynamique fait 54,402 % contre 54,411 % pour le code global et 54,521 % pour TWIN, écart −0,118 point, IC 95 % apparié mensuel [−1,538 ; +1,278]. Il bat nominalement le code de transition seul, mais pas le témoin global. Brier descriptivement inférieur à celui de TWIN, sans preuve propre. Les deux objectifs restent distincts : chaque prédiction de lettre voit le passé au sein du suffixe ; la direction J+1 n’est évaluée qu’après avoir reçu la fenêtre entière, garde de deux heures.

Les fixtures vérifient que des fréquences identiques ne donnent pas les mêmes transitions, que changer le suffixe ne change pas le choix, et que le futur hors fenêtre ne change rien. Bitstamp H1 et TWIN épinglés dans les [métriques](metrics.json), Ridge résiduel mensuel sur 1 826 origines, embargo 20 jours, minimum 90 TRAIN, deux replays privés exacts en 1,41 s ensemble à un thread.

```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/codecostdialect_d1.py daily611/a
```

Pas de réserve 2022–26, pas de prix/prévision par cas publiée ni d’intervention de marché.
