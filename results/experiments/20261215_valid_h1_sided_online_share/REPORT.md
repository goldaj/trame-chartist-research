# VALID · Séparer la mémoire des experts par direction ne suffit pas

Sur le menu CENSOR gelé, choisir à chaque heure un expert selon ses derniers succès dans les désaccords ne rejoint pas le potentiel rétrospectif. La mémoire séparée hausse/baisse rend moins d'erreurs que la mémoire commune en 2020, mais davantage en 2021 et davantage que CUT les deux années.

| H+1 | 2020, 8 760 h | 2021, 8 759 h |
|---|---:|---:|
| CUT | 56,819 % | 53,813 % |
| Vote avec CUT en cas d’égalité | 56,804 % | 53,756 % |
| Mémoire commune | 55,930 % | 53,141 % |
| Mémoire séparée selon le côté CUT | 56,304 % | 52,881 % |
| Mémoire séparée retardée de 24 h | 56,257 % | 52,993 % |
| Oracle qui connaît chaque réponse | 76,077 % | 72,554 % |

En 2021, le sélecteur par côté change 1 205 décisions, mais répare 561 erreurs et en crée 644. Écart −0,932 pp, IC apparié par semaines [−1,681 ; −0,175]. Brier 0,248647 contre 0,248218 CUT. L’arbitre utilise bien les quatre experts et n’est pas limité à un changement par bloc. La mémoire récente de qui a gagné n’indique pas de façon robuste qui gagnera maintenant ; ne pas ajuster les deux constantes sur ces mêmes fenêtres.

[Protocole](PROTOCOL.md) gelé au commit `b890a61d319754da7a32348b80f86aeef75878cb`. Rejeu à partir des sorties causales 2017 ; unité la plus récente utilisée : clôture de cible une heure strictement avant l’origine, 25h pour le témoin. Mutation des cibles non disponibles sans effet sur la décision courante. `python check.py <prédictions-CENSOR-épinglées.npz>`. [Comptes agrégés](metrics.json), [code](check.py). Réserve fermée.