# H+1 · Apprendre l'amplitude ne suffit pas à mieux prévoir la direction

Même représentation passée et même calibration hors TRAIN, mais deux objectifs : apprendre le signe ou apprendre signe × amplitude amortie. **L'amplitude n'améliore pas le modèle seul**, et les deux ajustements de CUT restent sous la référence. Le témoin qui décorrèle l'amplitude dans les mêmes mois et classes n'est pas systématiquement pire.

| Précision équilibrée | 2020, 8 760 h | 2021, 8 759 h |
|---|---:|---:|
| CUT | **56,82 %** | **53,81 %** |
| CUT + score calibré appris sur le signe | 56,79 % | 53,58 % |
| CUT + score calibré appris sur l'amplitude signée | 56,79 % | 53,68 % |
| CUT + amplitude mélangée dans chaque mois et direction | 56,85 % | 53,51 % |
| Signe, seul | 53,73 % | 51,99 % |
| Amplitude, seule | 53,41 % | 51,77 % |

L'ajustement par amplitude corrige 45 puis 54 erreurs et en crée 48 puis 66 ; il n'améliore pas le Brier. L'écart face à CUT vaut −0,026 puis −0,136 point (IC95 % par semaines respectivement −0,224/+0,176 et −0,394/+0,113). La représentation n'a pas assez de signal pour que cet autre objectif apporte un gain. Ce constat vise ce choix de régression et de caractéristiques, pas l'hypothèse générale que la taille des mouvements puisse aider.

17 517 cas TRAIN 2017–18, calibration 2019 sur 8 759 heures ; médiane d'amplitude 36,41 pb calculée en TRAIN uniquement. Les étiquettes directionnelles restent les étiquettes CUT et les amplitudes de cible servent uniquement à l'ajustement ; la prévision n'en reçoit aucune. Tests d'horloge et de mutation MONITOR passés. Rejeu `python check.py <archive M1> <CUT> <script des duels demi-heures>`. Aucune réserve ni valeur par cas publiée. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).