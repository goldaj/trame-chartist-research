# D1-293 DEALERSTAMP — adjudications nominales américaines à sept ans

[Protocole](../../../research/s3r_d1/PROTOCOL_293_DEALERSTAMP.md) · [Code](../../../research/token_grammar/dealerstamp_d1.py) · [Mesures](metrics.json)

L'[API Treasury Fiscal Data](https://fiscaldata.treasury.gov/datasets/treasury-securities-auctions-data/) fournit trois adjudications de janvier à mars 2019. Pour le 28 mars, elle concorde exactement avec le [communiqué TreasuryDirect d’époque](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2019/R_20190328_3.pdf) : bid-to-cover **2,54**, dealers **14,794 %** des montants compétitifs acceptés. Les deux autres résultats sont présents dans l'API, sans document d'époque vérifié dans ce cycle. Les trois dates d'émission sont distinctes de la date d'adjudication.

Le communiqué daté n'annonce pas d'heure publique précise ; pour un état lent, le 29 mars 00 h UTC est un cutoff conservateur, non une observation de l'instant de diffusion. Aucun événement H1 et aucun score. Deux GET bornés et relecture locale identique. Ce pilote ne démontre ni effectif suffisant, ni gain ; prochaine qualification par ténor et dates de résultats, avant un test COLLATERAL-THERMOSTAT. Aucun prix BTC, ordre ou réserve.
