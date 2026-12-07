# H1-383 GLDHEADER — la clôture de la part et la NAV sont distinctes

[Protocole](../../../research/s3r_exotic/PROTOCOL_383_GLDHEADER.md) · [Code](../../../research/token_grammar/gldheader_h1.py) · [Mesures](metrics.json)

Dans le [classeur du sponsor SPDR GLD](https://www.spdrgoldshares.com/usa/gld/), la date (A) accompagne une colonne **Closing Price** (B), distincte de **NAV/Share at 10:30am NYT** (D) et du prix indicatif **4:15pm NYT** (E). Une colonne **Daily Share Volume** (H) est annoncée. Cela ne qualifie ni l'heure de diffusion de B ni son caractère ajusté/non ajusté. Deux correspondances lexicales de droits dans Disclaimer, aucune conclusion de licence ni redistribution.

Le diagnostic repose sur le même hash que GLDZIP ; cinq assertions sur fixtures et relecture identique sans second appel. Aucun montant ni prix traité, aucune observation 2017–21 qualifiée et pas de fit. Étape suivante après une autre famille : clarifier les conditions et la définition/horloge de B avant un échantillonnage historique borné ; ne pas assigner à B l'heure annoncée pour E. Réserve fermée.
