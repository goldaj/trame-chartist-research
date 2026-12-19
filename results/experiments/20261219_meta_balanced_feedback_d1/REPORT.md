# Donner le même poids aux deux classes ne sauve pas le routeur J+1
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Même paire, même délai d’apprentissage, même [routeur à oubli fixe](../20261219_meta_fixed_share_d1_pair/REPORT.md). La version non pondérée est répliquée exactement. Les poids sont constants, déterminés avant les 731 dates de monitoring par les fréquences TRAIN.

| Règle | Exactitude équilibrée | Rappel hausse | Rappel non-hausse |
|---|---:|---:|---:|
| TWIN | 56,32 % | 55,28 % | 57,36 % |
| Retour uniforme | 54,27 % | 57,79 % | 50,75 % |
| Retour pondéré | 54,47 % | 57,29 % | 51,65 % |

Neuf décisions modifiées contre le routeur uniforme : cinq réparations et quatre nouvelles erreurs ; +0,20 point, borne −0,64. Le routeur pondéré reste −1,85 point sous TWIN, borne −4,39. La différence de fonction objectif ne suffit pas à expliquer le défaut de ce routeur. Ne pas raffiner ses constantes sur ce lot. Aucune réserve ni promotion. Test de préfixe et double rejeu identique : `b75ff192fe2ec470dca4a139f1722d09a0caee60391cb334b73b01df10a6e670` ; `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py TWIN.npz`.