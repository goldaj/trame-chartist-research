# Juillet réintégré : le 60 % du sous-lot ne se maintient pas

| Cohorte du second semestre 2021 | BTC+ETH factorisé | BTC seul | TWIN |
|---|---:|---:|---:|
| 148 jours appariés d’origine | 60,064 % | 59,324 % | 58,100 % |
| 32 jours nouvellement appariés | 46,761 % | 52,024 % | 45,142 % |
| 180 jours appariés après ajout | **57,595 %** | **57,929 %** | **55,183 %** |
| 183 jours avec repli | **57,231 %** | **57,590 %** | **54,809 %** |

Le modèle n’a pas été modifié. Les empreintes TRAIN, le lot d’origine, les décisions et probabilités de chaque bras sur ses 148 dates sont identiques bit pour bit. L’ajout de juillet et de la frontière d’août enlève l’avantage d’ETH face à BTC seul. Face à TWIN, le bras factorisé garde 39 corrections et 34 torts sur les 180 jours : écart exploratoire, pas de 60 % ni de confirmation. Le BTC seul gagne 42/36 sur ce lot.

La classification des dates nouvelles s'appuie sur le chevauchement de la fenêtre d'heures avec juillet, pas sur le mois de l'origine (le premier jour de juillet pouvait utiliser juin). La première vérification codée par mois a été corrigée en ce sens avant lecture de score. Trois fixtures UTC passées, [archive exacte qualifiée](../20261214_world_eth_july2021_archive_qualification/REPORT.md), deux rejeux sans puis avec ZIP de juillet. Une seule source d’entrée changée, pas de réserve ni de résultat par date.
