# Transport H+1 · durée terminale, transitions et support légal

[Préenregistrement](PREREGISTRATION.md) · [Code](run.py) · [Agrégats](metrics.json)

**Un gain local sur neuf corrections, non transporté.** 84/84 BA parent bit-identiques, 32 nouvelles évaluations, 16 SHA, 60 106 fixtures dont 32 768 mots exhaustifs et 364 préfixes causaux. Deux reprises byte-identiques 4,873/4,689 s, SHA-256 `c49706e43562f7d0905d785593886f51ebd8b6f28cff06af77aea09a4d2a6094`. 116 scores/rejeux, sans compter deux fois la répétition de reproductibilité. Même support, pas de passage des trous, réserve fermée.

| Bras (prior nominal) | BA août–sept 2019 | Borne vs LAST | BA nov–déc 2019 | Borne vs LAST | Borne vs COUNT | R0/D0 récent | R1/D1 récent |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| RUN | 54,511 | -1,040 | 56,704 | -0,750 | -0,756 | 4/0 | 0/8 |
| TRANS | 54,761 | -0,567 | 57,682 | 0,298 | 0,291 | 9/0 | 0/0 |
| RUN-COUNT | 55,025 | -0,841 | 56,953 | -0,675 | -0,668 | 7/11 | 11/8 |
| RUN-TRANS | 54,459 | -1,863 | 57,145 | -0,854 | -0,818 | 13/32 | 28/8 |
| RUN-ROT | 54,604 | -0,871 | 56,641 | -0,754 | -0,769 | 2/3 | 0/4 |
| RUN-LAG7 | 55,025 | 0,000 | 57,019 | 0,000 | -0,157 | 0/0 | 0/0 |
| TRANS-LAG7 | 52,933 | -3,279 | 56,929 | -1,002 | -1,044 | 35/0 | 0/35 |
| RUN-CAP3 | 54,954 | 0,000 | 57,019 | 0,000 | -0,157 | 0/0 | 0/0 |

LAST 54,954/57,019 %. TRANS récent **57,682 %**, neuf corrections de non-hausse, zéro dommage, borne de différence +0,298 point LAST et +0,291 COUNT, +0,522 rotation RUN, +0,298 RUN-LAG7. Borne absolue 55,357 %. Le même TRANS août–septembre 54,761 % (5R classe0/7D classe1, borne −0,567 LAST, −0,981 COUNT) ne transporte pas. Le budget récent ne suffit pas à justifier un nouveau modèle et les deux fenêtres ne sont pas un test de confirmation indépendant. Le retard TRANS-LAG7 récent 56,929 % ; il répare 35 non-hausses et dégrade 35 hausses, ce qui rappelle l'asymétrie des classes. Ne pas choisir le seul bon lot après lecture.

**Support légal :** RUN-COUNT58/144 états ; RUN-TRANS58/128 ; six autres alphabets complets. Zéro décision différente entre les deux variantes de prior réellement modifiées sur 5 340 comparaisons (2 670 heures × 2), 0/21 360 pour les huit. Les deux positifs en borne correspondent donc à un seul vecteur récent TRANS et sa copie LEGAL, non deux signaux. 985/969 codes RUN différents de rotation, 821/813 du retard. 8/7 vecteurs de décision distincts. 2/32 bornes positives LAST, 2/32 vs LAST+COUNT (deux noms pour un seul résultat), 0/32 scores ≥60 %. Pas de promotion ni de réglage supplémentaire.

## Attribution par état

[Audit détaillé de TRANS](../20261230_h1_trans_state_attribution/REPORT.md) : les 9 réparations récentes sans dommage sont toutes dans un seul état d'alternance stricte terminé par une non-hausse, 29 instances TRAIN et vote contradictoire entre moitiés TRAIN. Même état défavorable CAL et bloc ancien ; 21/2 670 heures MONITOR. Aucun résultat du rapport modifié.
