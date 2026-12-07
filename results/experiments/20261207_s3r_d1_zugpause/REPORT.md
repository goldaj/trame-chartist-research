# D1-172 ZUGPAUSE : deux voix, et laquelle se tait plus longtemps ?

Sur 1 826 clôtures cibles 2017–21 : **54,65 %** équilibré, contre **54,52 %** pour TWIN, écart 0,127 point (intervalle 95 % apparié mensuel [-0,722 ; 1,037]). Deux voix tournées 53,77 %, voix baissière tournée seule 54,03 %. Brier 0,247707 contre 0,247736. 68 décisions modifiées (masse 3,72 %) ; 3/5 années au-dessus de TWIN. Aucun gain établi.

Deux voix de quatre accents chacune ; on lit les pauses entre hausses indépendamment des pauses entre baisses. Les témoins conservent les accents mais déplacent le phrasé sur l'horloge UTC ; couverture entière, champ neutre si moins de quatre impulsions pour une voix. La fixture préserve les amplitudes ; le premier placement de test conservait par erreur la durée du plus long silence, corrigé avant toute estimation marché. Tests d'échelle, futur, écart de calendrier, TWIN gelé et deux exécutions identiques octet pour octet. Prix et prévisions par date privés.

[Protocole avant exécution](https://github.com/goldaj/trame-chartist-research/blob/663e398bf0ca96098115dc20edee7f859922424e/research/s3r_d1/PROTOCOL_172_ZUGPAUSE.md). Rejouer avec données Bitstamp et TWIN38 : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.zugpause_d1_172 --out daily172`. Réserves 2022–26 fermées ; pas d'ordres ni extrapolation de rentabilité.
