# WORLD — relier les signes BTC–or sans modifier les blocs individuels

Le couplage apprend à rapprocher (ou éloigner) les signes du dernier rendement des deux blocs et conserve exactement leurs distributions marginales. Les rangs à l'intérieur des anciennes cases « premier symbole ou autre » peuvent ainsi réellement changer. Ajustement antérieur à juillet 2021, comparaison juillet–décembre :

| Horizon | Top 20 indépendant | Signes synchrones | Témoin appris avec or décalé |
|---|---:|---:|---:|
| H+1 | 926 / 4 416 (20,97 %) | **951 / 4 416 (21,54 %)** | 926 / 4 416 |
| J+1 | 42 / 184 (22,83 %) | 41 / 184 (22,28 %) | 41 / 184 |

À H+1, 25 tokens supplémentaires au total dans le top 20 (+0,57 point), et 95 plutôt que 88 en première place. Le couple passe de 6,69876 à 6,68358 bits de perte logarithmique par cas ; le témoin décalé choisit un coefficient nul. À J+1, la perte probabiliste diminue légèrement (5,93225 → 5,92554 bits), mais aucun gain de récupération du token complet. Aucun seuil choisi sur les annonces.

C'est **un gain exploratoire pour le token complet à H+1**, pas une preuve indépendante ni un gain de direction BTC. La paire a déjà servi dans d'autres diagnostics de cette même période. Avant promotion, compter gains/pertes appariés, vérifier la stabilité par blocs temporels et prévoir un corpus nouveau réellement indépendant.

[Protocole avant fit](https://github.com/goldaj/trame-chartist-research/commit/e9f8c8f16816f6c0854b609f5d1b713c4fa6a49b), contrôle des marges et double rejeu à l'identique. Réserve fermée ; code `research/trame_parallel/world_signed_coupling.py`.
