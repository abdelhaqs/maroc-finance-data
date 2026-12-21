# Social media activity

Built by `python scripts/build.py` from `data/institutions/`. Do not edit by hand.

Latest post on each social page of the 253 institutions with `monitor` set to `high` or `normal`. The 107 institutions with `monitor: off` are left out.

A page is **quiet** when its latest post is 6 months or more older than the day it was checked, or when it has no posts. Change the limit with `social_quiet_months` in `data/categories.json`. A month-only date counts as the last day of that month.

| Pages | Count |
|---|---|
| Active | 71 |
| Quiet | 22 |
| Not checked yet | 384 |
| No page in the data | 535 |

## Quiet pages (22)

| Institution | Code | Group | Page | Last post | Checked |
|---|---|---|---|---|---|
| ACAL Solutions | `ACAL` | fintechs | [LinkedIn](https://www.linkedin.com/company/acal-solutions) | no posts | 2026-12-17 |
| CashClick | `CSHCLK` | fintechs | [LinkedIn](https://www.linkedin.com/company/cashclick-ma) | no posts | 2026-12-17 |
| CourtiZen | `CRTZN` | fintechs | [LinkedIn](https://www.linkedin.com/company/courtizen-ma) | no posts | 2026-12-17 |
| Dar Attamwil | `DARATM` | fintechs | [LinkedIn](https://www.linkedin.com/company/dar-attamwil) | 2026-04 | 2026-12-17 |
| DigiAssur | `DIGASR` | fintechs | [LinkedIn](https://www.linkedin.com/company/digiassur) | no posts | 2026-12-17 |
| DOKAN | `DOKAN` | fintechs | [LinkedIn](https://www.linkedin.com/company/dokanma) | no posts | 2026-12-17 |
| Done.ma | `DONE` | fintechs | [LinkedIn](https://www.linkedin.com/company/donedotma) | no posts | 2026-12-17 |
| eProgram | `EPROG` | fintechs | [LinkedIn](https://www.linkedin.com/company/eprogram4perks) | 2026-04 | 2026-12-17 |
| FinThread AI | `FINTHR` | fintechs | [LinkedIn](https://www.linkedin.com/company/finthread) | no posts | 2026-12-17 |
| Gwala | `GWALA` | fintechs | [LinkedIn](https://www.linkedin.com/company/gwalaco) | no posts | 2026-12-17 |
| HappyTaux | `HPTAUX` | fintechs | [LinkedIn](https://www.linkedin.com/company/happytaux) | no posts | 2026-12-17 |
| inyad | `INYAD` | fintechs | [LinkedIn](https://www.linkedin.com/company/inyad) | no posts | 2026-12-17 |
| Mazma | `MAZMA` | fintechs | [LinkedIn](https://www.linkedin.com/company/mazma) | no posts | 2026-12-17 |
| Nommo | `NOMMO` | fintechs | [LinkedIn](https://www.linkedin.com/company/nommo1) | no posts | 2026-12-17 |
| Paycov | `PAYCOV` | fintechs | [LinkedIn](https://www.linkedin.com/company/paycov) | no posts | 2026-12-17 |
| Skills & Smart | `SKLSM` | fintechs | [LinkedIn](https://www.linkedin.com/company/skills-and-smart) | no posts | 2026-12-17 |
| SYGMA.AI | `SYGMA` | fintechs | [LinkedIn](https://www.linkedin.com/company/sygma-ai) | no posts | 2026-12-17 |
| Talaty | `TALATY` | fintechs | [LinkedIn](https://www.linkedin.com/company/talaty) | no posts | 2026-12-17 |
| UPay | `UPAY` | fintechs | [LinkedIn](https://www.linkedin.com/company/upaymaroc) | no posts | 2026-12-17 |
| Wisapay | `WISAPY` | fintechs | [LinkedIn](https://www.linkedin.com/company/wisapay-bnpl) | 2026-04 | 2026-12-17 |
| Zyplow | `ZYPLOW` | fintechs | [LinkedIn](https://www.linkedin.com/company/zyplow) | 2026-04 | 2026-12-17 |
| Espace Cash | `ESPCAS` | payments | [LinkedIn](https://www.linkedin.com/company/espace-cash) | no posts | 2026-12-17 |

## All monitored institutions

Each cell is the date of the latest post, linked to the page. `not checked` means the page has no `last_post` yet, and `–` means the data has no page for that network.

| Institution | Code | Group | Monitor | LinkedIn | Facebook | Instagram | X |
|---|---|---|---|---|---|---|---|
| Al Akhdar Bank | `AKHDAR` | banks | high | [not checked](https://www.linkedin.com/company/al-akhdar-bank) | [not checked](https://www.facebook.com/alakhdarbanque) | [not checked](https://www.instagram.com/al_akhdar_bank/) | – |
| Al Barid Bank | `ABB` | banks | high | [not checked](https://www.linkedin.com/company/al-barid-bank) | [not checked](https://www.facebook.com/albaridbankofficiel) | [not checked](https://www.instagram.com/albaridbank.officiel/) | – |
| Arab Bank Maroc | `ARAB` | banks | high | – | [not checked](https://www.facebook.com/ArabBank) | [not checked](https://www.instagram.com/arabbank/) | – |
| Arreda | `ARREDA` | banks | high | – | [not checked](https://www.facebook.com/ArredaBank) | – | – |
| Attijari International Bank | `AIB` | banks | high | – | – | – | – |
| Attijariwafa bank | `AWB` | banks | high | [not checked](https://www.linkedin.com/company/attijariwafa-bank) | [not checked](https://www.facebook.com/AttijariwafabankGroupe) | [not checked](https://www.instagram.com/attijariwafabank.officiel/) | [not checked](https://x.com/AttijariwafaB) |
| Attijariwafa bank CIB | `ATTBAN` | banks | high | [not checked](https://www.linkedin.com/company/attijari-cib) | – | – | – |
| Banco Sabadell (succursale Casablanca) | `SABAD` | banks | high | – | – | – | – |
| Bank Al Amal | `ALAMAL` | banks | high | – | – | – | – |
| Bank Al Karam (ex BTI Bank) | `BTI` | banks | high | [not checked](https://www.linkedin.com/company/bankalkaram) | [not checked](https://www.facebook.com/BankAlKaram) | [not checked](https://www.instagram.com/bankalkaram/) | [not checked](https://x.com/BankAlKaram) |
| Bank Al Yousr | `YOUSR` | banks | high | [not checked](https://www.linkedin.com/company/bank-al-yousr-recrutement) | [not checked](https://www.facebook.com/AlYousrBank) | [not checked](https://www.instagram.com/bank_al_yousr/) | – |
| Bank Assafa | `ASSAFA` | banks | high | [not checked](https://www.linkedin.com/company/bank-assafa) | [not checked](https://www.facebook.com/BankAssafaOfficielle) | [not checked](https://www.instagram.com/bank_assafa/) | – |
| Bank of Africa (ex BMCE Bank) | `BOA` | banks | high | [not checked](https://www.linkedin.com/company/bank-of-africa-bmce-group) | [not checked](https://www.facebook.com/BMCEBankOfAfrica) | [not checked](https://www.instagram.com/bank_of_africa/) | [not checked](https://x.com/Bank_OfAfrica) |
| Banque Centrale Populaire (Groupe BCP) | `BCP` | banks | high | [not checked](https://www.linkedin.com/company/bcp-bank) | [not checked](https://www.facebook.com/PopulaireEtDigitale) | [not checked](https://www.instagram.com/banque_populaire_officiel/) | [not checked](https://x.com/BP_Maroc) |
| Banque Populaire du Maroc (Groupe) | `BANPOP` | banks | high | [not checked](https://www.linkedin.com/company/banque-populaire-maroc) | [not checked](https://www.facebook.com/PopulaireEtDigitale) | [not checked](https://www.instagram.com/banque_populaire_officiel/) | [not checked](https://x.com/BP_Maroc) |
| BCP Securities Services (ex Mediafinance) | `BCPSS` | banks | high | [not checked](https://www.linkedin.com/company/mediafinance) | – | – | – |
| BMCE Capital | `BMCEK` | banks | high | [not checked](https://www.linkedin.com/company/bmce-capital) | [not checked](https://www.facebook.com/bmcecapitalBOA) | – | – |
| BMCI | `BMCI` | banks | high | [not checked](https://www.linkedin.com/company/bmciofficiel) | [not checked](https://www.facebook.com/bmciofficiel) | [not checked](https://www.instagram.com/bmciofficiel/) | [not checked](https://x.com/BMCI_BNPP) |
| BMCI Najmah | `NAJMAH` | banks | high | – | – | – | – |
| BMCI Offshore | `BMCIOF` | banks | high | – | – | – | – |
| CaixaBank (succursale Maroc) | `CAIXA` | banks | high | – | – | – | – |
| CDG Capital | `CDGK` | banks | high | [not checked](https://www.linkedin.com/company/cdg-capital) | – | – | [not checked](https://x.com/CDGCapital_News) |
| CFG Bank | `CFG` | banks | high | [not checked](https://www.linkedin.com/company/cfg-bank) | [not checked](https://www.facebook.com/CFGBank) | [not checked](https://www.instagram.com/cfg_bank/) | [not checked](https://x.com/CFG_Bank) |
| Chaabi International Bank Offshore | `CIBO` | banks | high | [not checked](https://www.linkedin.com/company/chaabi-international-bank-offshore) | – | – | – |
| CIH Bank | `CIH` | banks | high | [not checked](https://www.linkedin.com/company/cihbank) | [not checked](https://www.facebook.com/cihbank) | [not checked](https://www.instagram.com/cihbankma/) | [not checked](https://x.com/cihbank) |
| Citibank Maghreb | `CITI` | banks | high | – | – | – | – |
| Crédit Agricole du Maroc | `CAM` | banks | high | [not checked](https://www.linkedin.com/company/credit-agricole-du-maroc) | [not checked](https://www.facebook.com/CreditAgricoleduMaroc) | [not checked](https://www.instagram.com/creditagricolemaroc/) | [not checked](https://x.com/Credit_Agri_mar) |
| Crédit du Maroc | `CDM` | banks | high | [not checked](https://www.linkedin.com/company/credit-du-maroc) | [not checked](https://www.facebook.com/creditdumaroc) | [not checked](https://www.instagram.com/credit_du_maroc/) | [not checked](https://x.com/creditdumaroc) |
| Dar Al Amane | `DAMANE` | banks | high | [not checked](https://www.linkedin.com/company/dar-al-amane) | [not checked](https://www.facebook.com/DarAlAmane.ma) | [not checked](https://www.instagram.com/daralamane.ma/) | [not checked](https://x.com/DarAlAmane) |
| Fonds d'Équipement Communal | `FEC` | banks | high | – | – | – | – |
| Saham Bank (ex Société Générale Maroc) | `SAHAM` | banks | high | [not checked](https://www.linkedin.com/company/saham-bank-officiel) | [not checked](https://www.facebook.com/sahambankofficiel) | [not checked](https://www.instagram.com/sahambankofficiel/) | [not checked](https://x.com/saham_bank) |
| Umnia Bank | `UMNIA` | banks | high | [not checked](https://www.linkedin.com/company/umniabank) | [not checked](https://www.facebook.com/UmniaBank) | [not checked](https://www.instagram.com/umnia_bank/) | – |
| Union Marocaine de Banques | `UMB` | banks | high | [not checked](https://www.linkedin.com/company/union-marocaine-de-banques-s-a-) | – | – | – |
| APEP (Association Professionnelle des Etablissements de Paiement) | `APEP` | ecosystem | normal | [not checked](https://www.linkedin.com/company/apep.ma) | – | – | – |
| Morocco Fintech Center | `MFC` | ecosystem | normal | [not checked](https://www.linkedin.com/company/morocco-fintech-center) | – | [not checked](https://www.instagram.com/moroccofintechcenter/) | – |
| Al Amana Microfinance | `AMANA` | financing | normal | [not checked](https://www.linkedin.com/company/alamana-microfinance-maroc) | [not checked](https://www.facebook.com/AlAmanamicrofinanceMaroc) | [not checked](https://www.instagram.com/alamana_microfinance/) | [not checked](https://x.com/AlamanaMaroc) |
| Al Karama | `KARAMA` | financing | normal | [not checked](https://www.linkedin.com/company/fondation-al-karama) | [not checked](https://www.facebook.com/Alkarama.microfinance) | – | – |
| AMOS (Association Oued Serou) | `AMOS` | financing | normal | – | – | – | – |
| AMSSF | `AMSSF` | financing | normal | – | [not checked](https://www.facebook.com/p/AMSSF-100066992568984) | – | – |
| Assalaf Al Akhdar | `ASLAKH` | financing | normal | – | – | – | – |
| Association Ismailia de Micro-Crédit | `AIMC` | financing | normal | – | – | – | – |
| Atil Microcrédit | `ATIL` | financing | normal | – | – | – | – |
| Attadamoune Micro-Finance | `ATDMN` | financing | normal | – | [not checked](https://www.facebook.com/p/Association-attadamoune-micro-finance-100069892610750) | – | – |
| Attawfiq Micro-Finance (ex Fondation BP) | `ATWFQ` | financing | normal | – | [not checked](https://www.facebook.com/AttawfiqOfficiel) | [not checked](https://www.instagram.com/attawfiqmicrofinance/) | – |
| Attijari Factoring Maroc | `ATTFAC` | financing | normal | – | – | – | – |
| AXA Crédit (ex Acred) | `AXACR` | financing | normal | [not checked](https://www.linkedin.com/company/stellantissalaf) | – | – | – |
| Bab Rizq Jameel | `BABRZQ` | financing | normal | – | [not checked](https://www.facebook.com/BabRizqJameelMaroc) | – | – |
| BMCI Leasing | `BMCILS` | financing | normal | – | – | – | – |
| Caisse de Dépôt et de Gestion | `CDG` | financing | normal | [not checked](https://www.linkedin.com/company/cdgmaroc) | [not checked](https://www.facebook.com/GroupeCDG) | – | [not checked](https://x.com/GroupeCDG) |
| CAM Leasing | `CAMLSG` | financing | normal | – | – | – | – |
| CDG Invest | `CDGINV` | financing | normal | [not checked](https://www.linkedin.com/company/cdg-invest) | – | – | [not checked](https://x.com/CdgInvest) |
| Cetelem Maroc | `CETLM` | financing | normal | – | – | – | – |
| Chaabi Leasing | `CHBLSG` | financing | normal | – | – | – | – |
| Crédit du Maroc Leasing et Factoring | `CDMLSG` | financing | normal | – | – | – | – |
| Dar Ad-Damane | `DARDMN` | financing | normal | [not checked](https://www.linkedin.com/company/dar-ad-damane) | – | – | – |
| Dar Salaf | `DRSLF` | financing | normal | [not checked](https://www.linkedin.com/company/dar-salaf) | [not checked](https://www.facebook.com/darsalaf) | [not checked](https://www.instagram.com/darsalaf/) | – |
| Diac Salaf | `DIAC` | financing | normal | [not checked](https://www.linkedin.com/company/diac-salaf-s-a-) | – | – | – |
| Eqdom | `EQDOM` | financing | normal | [not checked](https://www.linkedin.com/company/eqdom) | [not checked](https://www.facebook.com/EQDOM.OFFICIEL) | [not checked](https://www.instagram.com/eqdom_maroc/) | – |
| Finacred | `FINCRD` | financing | normal | – | – | – | – |
| Finéa (ex CMM) | `FINEA` | financing | normal | [not checked](https://www.linkedin.com/company/finea-groupe-cdg) | [not checked](https://www.facebook.com/Finea.CDG) | – | – |
| Fondation Ardi | `ARDI` | financing | normal | [not checked](https://www.linkedin.com/company/ardi-microfinance) | [not checked](https://www.facebook.com/p/Fondation-Ardi-100063718763355) | [not checked](https://www.instagram.com/ardimicrofinance/) | – |
| Fondation Arrawaj | `ARWAJ` | financing | normal | [not checked](https://www.linkedin.com/company/fondation-arrawaj) | [not checked](https://www.facebook.com/fondationarrawaj) | [not checked](https://www.instagram.com/fondationarrawaj/) | – |
| Fondation Micro-Crédit du Nord | `FMCN` | financing | normal | – | – | – | – |
| Fonds Mohammed VI pour l'Investissement | `FMVI` | financing | normal | [not checked](https://www.linkedin.com/company/fonds-mohammed-vi-pour-l-investissement) | – | – | – |
| Inmaa | `INMAA` | financing | normal | – | – | – | – |
| Jaïda | `JAIDA` | financing | normal | [not checked](https://www.linkedin.com/company/fonds-jaida) | [not checked](https://www.facebook.com/jaida.maroc1) | – | – |
| Maghrebail | `MGRBL` | financing | normal | [not checked](https://www.linkedin.com/company/maghrebail) | [not checked](https://www.facebook.com/Maghrebail) | [not checked](https://www.instagram.com/maghrebail/) | – |
| Maroc Factoring | `MARFAC` | financing | normal | [not checked](https://www.linkedin.com/company/maroc-factoring-sa) | – | – | – |
| Maroc Leasing | `MARLSG` | financing | normal | [not checked](https://www.linkedin.com/company/maroc-leasing) | – | – | – |
| RCI Finance Maroc | `RCIFM` | financing | normal | – | – | – | – |
| Safacred (CAM Leasing) | `SAFAC` | financing | normal | – | – | – | – |
| Salaf | `SALAF` | financing | normal | – | – | – | – |
| Salafin | `SALFIN` | financing | normal | [not checked](https://www.linkedin.com/company/salafin-sa-groupe-bmce-bank) | [not checked](https://www.facebook.com/SalafinMaroc) | [not checked](https://www.instagram.com/salafin.officiel/) | – |
| Sofac Crédit | `SOFAC` | financing | normal | [not checked](https://www.linkedin.com/company/sofac-sa) | [not checked](https://www.facebook.com/SofacMaroc) | [not checked](https://www.instagram.com/sofac.officiel/) | – |
| Sogefinancement | `SOGFIN` | financing | normal | – | – | – | – |
| Sogelease Maroc (Saham Leasing) | `SOGLSE` | financing | normal | – | – | – | – |
| Sonac | `SONAC` | financing | normal | [not checked](https://www.linkedin.com/company/societe-nordafricaine-de-credit-sonac) | – | – | – |
| Sorec Crédit | `SOREC` | financing | normal | – | – | – | – |
| Tamwil El Fellah | `TMWFEL` | financing | normal | – | – | – | – |
| Tamwilcom (ex CCG) | `TMWLC` | financing | normal | [not checked](https://www.linkedin.com/company/tamwilcom-maroc) | [not checked](https://www.facebook.com/TamwilcomMaroc) | – | [not checked](https://x.com/tamwilcom_maroc) |
| Taslif | `TASLIF` | financing | normal | [not checked](https://www.linkedin.com/company/taslif) | – | – | – |
| Tawada | `TAWADA` | financing | normal | – | – | – | – |
| Vivalis (ex Assalaf Chaabi) | `VIVAL` | financing | normal | [not checked](https://www.linkedin.com/company/vivalis-salaf---groupe-banque-populaire) | [not checked](https://www.facebook.com/salafvivalis) | [not checked](https://www.instagram.com/vivalis_salaf/) | – |
| Wafa Immobilier (Attijari Immobilier) | `WAFIMM` | financing | normal | [not checked](https://www.linkedin.com/company/wafa-immobilier-officiel) | [not checked](https://www.facebook.com/Wafaimmobiliermaroc) | [not checked](https://www.instagram.com/wafaimmobilier.officiel/) | – |
| Wafabail | `WAFBL` | financing | normal | [not checked](https://www.linkedin.com/company/wafa-bail) | [not checked](https://www.facebook.com/p/Wafabail-61578488752957) | [not checked](https://www.instagram.com/wafabailofficiel/) | – |
| Wafasalaf | `WAFSLF` | financing | normal | [not checked](https://www.linkedin.com/company/wafasalaf) | [not checked](https://www.facebook.com/wafasalaf) | [not checked](https://www.instagram.com/wafasalaf/) | [not checked](https://x.com/Wafasalaf) |
| 9or3a Cash | `9OR3A` | fintechs | high | [not checked](https://www.linkedin.com/company/9or3a-cash) | – | – | – |
| ACAL Solutions | `ACAL` | fintechs | high | **[no posts](https://www.linkedin.com/company/acal-solutions)** quiet | [not checked](https://www.facebook.com/acalsolutions) | – | – |
| AFDAL | `AFDAL` | fintechs | high | [not checked](https://www.linkedin.com/company/afdal) | [not checked](https://www.facebook.com/MeilleurCredit.ma) | – | – |
| AFRIKARD Maroc | `AFRKRD` | fintechs | high | [2026-12-11](https://www.linkedin.com/company/afrikardmaroc) | – | – | – |
| AgroConform | `AGROCF` | fintechs | high | [2026-11](https://www.linkedin.com/company/agroconform) | – | – | – |
| Akkan Crowdfunding | `AKKAN` | fintechs | high | [2026-10](https://www.linkedin.com/company/akkan-crowdfunding) | [not checked](https://www.facebook.com/akkan.crowdfunding) | [not checked](https://www.instagram.com/akkan.ma) | – |
| ALIEXPERT | `ALIEXP` | fintechs | high | [not checked](https://www.linkedin.com/company/aliexpert) | – | – | – |
| Alif Invest (Alif Crowd) | `ALIF` | fintechs | high | [2026-12-16](https://www.linkedin.com/company/alifcrowd) | [not checked](https://www.facebook.com/alifcrowd) | [not checked](https://www.instagram.com/alifcrowd/) | [not checked](https://x.com/alifcrowd) |
| Alya (Alya Pay) | `ALYA` | fintechs | high | [2026-12-03](https://www.linkedin.com/company/alyapay) | [not checked](https://www.facebook.com/p/Alya-Pay-61578693584761/) | [not checked](https://www.instagram.com/alya.pay/) | – |
| ARchain | `ARCHN` | fintechs | high | [2026-12-13](https://www.linkedin.com/company/archain-trusttech) | [not checked](https://www.facebook.com/ARchainIA) | – | – |
| Arkeo Partners | `ARKEO` | fintechs | high | [not checked](https://www.linkedin.com/company/arkeopartners) | – | – | – |
| Babaa | `BABAA` | fintechs | high | [2026-11](https://www.linkedin.com/company/babaa-maroc) | – | – | – |
| Breedj | `BREEDJ` | fintechs | high | [2026-12-16](https://www.linkedin.com/company/breedj) | [not checked](https://www.facebook.com/Breedj.africa/) | – | – |
| CashClick | `CSHCLK` | fintechs | high | **[no posts](https://www.linkedin.com/company/cashclick-ma)** quiet | [not checked](https://www.facebook.com/cashclick.ma) | [not checked](https://www.instagram.com/cashclick.ma/) | – |
| Cashless MA | `CSHLSS` | fintechs | high | [not checked](https://www.linkedin.com/company/cashless-ma) | [not checked](https://www.facebook.com/profile.php?id=61559768834380) | [not checked](https://www.instagram.com/cashlessma/) | – |
| Chari | `CHARI` | fintechs | high | [2026-12-15](https://www.linkedin.com/company/gochari) | [not checked](https://www.facebook.com/charimaroc) | [not checked](https://www.instagram.com/chari.maroc/) | [not checked](https://x.com/ChariMaroc) |
| CorailBusiness | `CORAIL` | fintechs | high | [2026-06](https://www.linkedin.com/company/corail) | [not checked](https://www.facebook.com/getCorail) | [not checked](https://instagram.com/corail) | – |
| CourtiZen | `CRTZN` | fintechs | high | **[no posts](https://www.linkedin.com/company/courtizen-ma)** quiet | – | – | – |
| Cypherleak | `CYPHER` | fintechs | high | [not checked](https://www.linkedin.com/company/cypherleak) | – | – | – |
| Dar Attamwil | `DARATM` | fintechs | high | **[2026-04](https://www.linkedin.com/company/dar-attamwil)** quiet | [not checked](https://www.facebook.com/p/Dar-Attamwil-%D8%AF%D8%A7%D8%B1-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-100057570934359) | [not checked](https://www.instagram.com/darattamwil) | – |
| Daret | `DARET` | fintechs | high | [2026-11](https://www.linkedin.com/company/daretapp) | – | – | – |
| Dashy | `DASHY` | fintechs | high | [2026-10](https://www.linkedin.com/company/dashypay) | [not checked](https://www.facebook.com/profile.php?id=61590146800050) | [not checked](https://www.instagram.com/dashypay/) | [not checked](https://x.com/Dashypay1) |
| Dealkhir | `DEALKH` | fintechs | high | [2026-11](https://www.linkedin.com/company/dealkhir) | [not checked](https://web.facebook.com/Dealkhir/) | [not checked](https://www.instagram.com/dealkhir.ma/) | – |
| Detroit Funding | `DETROI` | fintechs | high | [not checked](https://www.linkedin.com/company/detroit-funding) | – | – | – |
| Deviz | `DEVIZ` | fintechs | high | [2026-12-16](https://www.linkedin.com/company/deviz-app) | – | [not checked](https://www.instagram.com/deviz.app) | – |
| DigiAssur | `DIGASR` | fintechs | high | **[no posts](https://www.linkedin.com/company/digiassur)** quiet | [not checked](https://www.facebook.com/digiassur.ma/) | [not checked](https://www.instagram.com/digiassur.ma/) | – |
| Dino | `DINO` | fintechs | high | [not checked](https://www.linkedin.com/company/dinoinsure) | – | [not checked](https://www.instagram.com/dinoassure) | – |
| Direct Devise | `DIRDEV` | fintechs | high | [not checked](https://www.linkedin.com/company/direct-devise) | – | – | – |
| DOKAN | `DOKAN` | fintechs | high | **[no posts](https://www.linkedin.com/company/dokanma)** quiet | [not checked](https://www.facebook.com/DokanMaroc) | – | – |
| Done.ma | `DONE` | fintechs | high | **[no posts](https://www.linkedin.com/company/donedotma)** quiet | [not checked](https://facebook.com/donedotma/) | [not checked](https://www.instagram.com/donedotma/) | [not checked](https://x.com/donedotma/) |
| EcoFinance Analytics | `ECOFIN` | fintechs | high | [2026-08](https://www.linkedin.com/company/ecofinance-analytics-ma) | – | [not checked](https://www.instagram.com/ecofinanceanalytics/) | – |
| Egle Invest | `EGLE` | fintechs | high | [2026-11-19](https://www.linkedin.com/company/egle-invest) | [not checked](https://www.facebook.com/Egle.invest) | [not checked](https://www.instagram.com/egle_invest/) | – |
| eProgram | `EPROG` | fintechs | high | **[2026-04](https://www.linkedin.com/company/eprogram4perks)** quiet | [not checked](https://www.facebook.com/eprogram.morocco) | [not checked](https://www.instagram.com/eprogram_ma/) | – |
| Estaly | `ESTALY` | fintechs | high | [2026-06](https://www.linkedin.com/company/estaly) | – | [not checked](https://www.instagram.com/estaly.co/) | [not checked](https://twitter.com/join_estaly) |
| Fantastic | `FANTAS` | fintechs | high | [2026-12-14](https://www.linkedin.com/company/fantastic.app) | [not checked](https://www.facebook.com/Fantastic.Application/) | [not checked](https://www.instagram.com/fantastic.app/) | – |
| FAYZPAY | `FAYZP` | fintechs | high | [not checked](https://www.linkedin.com/company/fayzpay) | – | – | – |
| Finamina | `FINAMN` | fintechs | high | [2026-11-26](https://www.linkedin.com/company/finamina) | – | – | – |
| FinThread AI | `FINTHR` | fintechs | high | **[no posts](https://www.linkedin.com/company/finthread)** quiet | – | – | – |
| FutureSight | `FUTSGT` | fintechs | high | [2026-11](https://www.linkedin.com/company/futuresight-ma) | – | – | – |
| Global Transactions Solutions (GTS) | `GTS` | fintechs | high | [2026-09](https://www.linkedin.com/company/trainvestment) | – | – | [not checked](https://x.com/GTS20182018) |
| Guppy | `GUPPY` | fintechs | high | [2026-11](https://www.linkedin.com/company/aiguppy) | – | – | – |
| Gwala | `GWALA` | fintechs | high | **[no posts](https://www.linkedin.com/company/gwalaco)** quiet | – | [not checked](https://www.instagram.com/gwala_co) | – |
| HappyTaux | `HPTAUX` | fintechs | high | **[no posts](https://www.linkedin.com/company/happytaux)** quiet | – | – | – |
| Hsabati | `HSABTI` | fintechs | high | [2026-06](https://www.linkedin.com/company/hsabati) | [not checked](https://www.facebook.com/hsabati) | [not checked](https://www.instagram.com/hsabati_maroc/) | [not checked](https://twitter.com/hsabati_maroc) |
| INDATACORE | `INDATA` | fintechs | high | [2026-12-16](https://www.linkedin.com/company/indatacore) | [not checked](https://www.facebook.com/Indatacore) | [not checked](https://www.instagram.com/indatacore/) | – |
| INEO | `INEO` | fintechs | high | [2026-12-12](https://www.linkedin.com/company/ineo-app) | [not checked](https://www.facebook.com/profile.php?id=100076477209235) | [not checked](https://www.instagram.com/ineo_app/) | – |
| inyad | `INYAD` | fintechs | high | **[no posts](https://www.linkedin.com/company/inyad)** quiet | [not checked](https://www.facebook.com/inyad.inc) | [not checked](https://www.instagram.com/inyad_morocco) | – |
| Joro Cash | `JORO` | fintechs | high | – | [not checked](https://www.facebook.com/p/Joro-Cash-61573850802680) | [not checked](https://www.instagram.com/jorocash_officiel) | – |
| Kayros | `KAYROS` | fintechs | high | [2026-11](https://www.linkedin.com/company/kayrosinsurtech) | – | – | – |
| Kenz’up | `KENZUP` | fintechs | high | [2026-12-11](https://www.linkedin.com/company/kenz-up) | [not checked](https://www.facebook.com/Kenzupofficiel/) | [not checked](https://www.instagram.com/kenzup.officiel) | – |
| Kiwi Collecte | `KIWI` | fintechs | high | [2026-12-16](https://www.linkedin.com/company/kiwi-collecte) | [not checked](https://www.facebook.com/profile.php?id=100088435016613) | [not checked](https://www.instagram.com/kiwi_collecte) | – |
| KiwiCrowd (49KOENING) | `KWCRWD` | fintechs | high | – | – | – | – |
| Klaim.ai | `KLAIM` | fintechs | high | [2026-12-10](https://www.linkedin.com/company/klaim-ai) | [not checked](https://facebook.com/profile.php?id=100063848329885) | [not checked](https://instagram.com/klaim.ai/) | [not checked](https://x.com/AiKlaim) |
| KONTA | `KONTA` | fintechs | high | [2026-12-12](https://www.linkedin.com/company/kontatech) | [not checked](https://www.facebook.com/konta.tech/) | – | [not checked](https://x.com/kontatech) |
| Linka (PROCIA) | `LINKA` | fintechs | high | [2026-12-10](https://www.linkedin.com/company/wprocia) | – | – | – |
| Lotus Capital | `LOTUS` | fintechs | high | [2026-12-03](https://www.linkedin.com/company/lotus-capital-gestion) | – | [not checked](https://www.instagram.com/lotuscapitalinvest/) | [not checked](https://x.com/LotusCapitalinv) |
| Low-tech Farm | `LOWTEK` | fintechs | high | – | – | – | – |
| loyaPay | `LOYAP` | fintechs | high | [not checked](https://www.linkedin.com/company/loyapay) | – | – | – |
| Maelly | `MAELLY` | fintechs | high | – | – | – | – |
| Manageo | `MANAGO` | fintechs | high | [2026-11](https://www.linkedin.com/company/manageoio) | [not checked](https://www.facebook.com/manageo.io) | [not checked](https://www.instagram.com/manageo.io) | [not checked](https://x.com/manageo_ma) |
| Mazma | `MAZMA` | fintechs | high | **[no posts](https://www.linkedin.com/company/mazma)** quiet | [not checked](https://www.facebook.com/Mazma.Maroc) | – | – |
| MEDICLIC | `MEDCLC` | fintechs | high | [2026-09](https://www.linkedin.com/company/mediclicpro) | [not checked](https://www.facebook.com/mediclic.ma) | [not checked](https://www.instagram.com/mediclic.maroc/) | – |
| Mo7asib | `MO7SB` | fintechs | high | – | – | – | – |
| MOASHEER.MA | `MOASHR` | fintechs | high | [2026-12-12](https://www.linkedin.com/company/moasheer-ma-li) | – | – | – |
| MyLegal | `MYLEG` | fintechs | high | [2026-12-10](https://www.linkedin.com/company/mylegal-maroc) | – | [not checked](https://www.instagram.com/mylegal_maroc/) | – |
| NFC Retail | `NFCRTL` | fintechs | high | [not checked](https://www.linkedin.com/company/nfc-retail) | – | – | – |
| Nickel | `NICKEL` | fintechs | high | [not checked](https://www.linkedin.com/company/nickel-ma) | – | [not checked](https://www.instagram.com/nickel.ma) | – |
| Nommo | `NOMMO` | fintechs | high | **[no posts](https://www.linkedin.com/company/nommo1)** quiet | – | [not checked](https://www.instagram.com/nommo.ma/) | – |
| ORA Technologies | `ORA` | fintechs | high | [2026-12-10](https://www.linkedin.com/company/ora-technologies-sas) | [not checked](https://www.facebook.com/oratechnologiesma) | [not checked](https://www.instagram.com/ora.technologies) | – |
| Orchedia | `ORCHED` | fintechs | high | – | – | – | – |
| ORKI | `ORKI` | fintechs | high | [not checked](https://www.linkedin.com/company/orki-money) | – | – | – |
| Paycov | `PAYCOV` | fintechs | high | **[no posts](https://www.linkedin.com/company/paycov)** quiet | – | – | – |
| PayLik | `PAYLIK` | fintechs | high | [not checked](https://www.linkedin.com/company/paylik) | – | [not checked](https://www.instagram.com/paylik.ma) | – |
| Payma | `PAYMA` | fintechs | high | – | – | – | – |
| PayTic | `PAYTIC` | fintechs | high | [not checked](https://www.linkedin.com/company/paytic) | – | – | [not checked](https://x.com/PayTicConnect) |
| Premium Technology and Services (PTS) | `PTS` | fintechs | high | [2026-12-14](https://www.linkedin.com/company/ptsmaroc) | – | – | – |
| Rapid Intelligence | `RAPID` | fintechs | high | – | – | – | – |
| SADAD | `SADAD` | fintechs | high | – | – | – | – |
| Sahl Financial | `SAHLF` | fintechs | high | [2026-12-10](https://www.linkedin.com/company/sahl-financial) | – | – | – |
| Sawt Pay (Dyadeo) | `SAWTPY` | fintechs | high | [2026-12-03](https://www.linkedin.com/company/dyadeomaroc) | – | – | – |
| Skills & Smart | `SKLSM` | fintechs | high | **[no posts](https://www.linkedin.com/company/skills-and-smart)** quiet | [not checked](https://www.facebook.com/Skillsandsmart) | – | – |
| Skills & Smart Assurtech Maroc | `SKLSMA` | fintechs | high | [not checked](https://www.linkedin.com/company/skills-smart-assurtech-maroc) | – | – | – |
| Solya | `SOLYA` | fintechs | high | [2026-06](https://www.linkedin.com/company/solyafintech) | – | – | – |
| SOWIT | `SOWIT` | fintechs | high | [2026-12-03](https://www.linkedin.com/company/sowit) | [not checked](https://web.facebook.com/sowitcompany/) | [not checked](https://www.instagram.com/sowit_fr/) | [not checked](https://x.com/sowit_) |
| Spotter | `SPOTR` | fintechs | high | [not checked](https://www.linkedin.com/company/spotter-africa) | – | – | – |
| SURELIYA.MA | `SURLY` | fintechs | high | [not checked](https://www.linkedin.com/company/sureliya-ma) | – | [not checked](https://www.instagram.com/sureliya.ma/) | – |
| SYGMA.AI | `SYGMA` | fintechs | high | **[no posts](https://www.linkedin.com/company/sygma-ai)** quiet | – | – | – |
| Talaty | `TALATY` | fintechs | high | **[no posts](https://www.linkedin.com/company/talaty)** quiet | – | – | – |
| tesselate Group | `TESSEL` | fintechs | high | [2026-12-15](https://www.linkedin.com/company/tesselategroup) | – | – | – |
| Tookeez | `TOOKZ` | fintechs | high | [2026-12-10](https://www.linkedin.com/company/tookeez) | [not checked](https://www.facebook.com/tookeez.officiel) | [not checked](https://www.instagram.com/tookeez.officiel/) | – |
| Trinnova Solutions | `TRINNV` | fintechs | high | – | – | – | – |
| UPay | `UPAY` | fintechs | high | **[no posts](https://www.linkedin.com/company/upaymaroc)** quiet | [not checked](https://www.facebook.com/UPayMaroc) | [not checked](https://www.instagram.com/upaymaroc) | – |
| VOVE ID | `VOVE` | fintechs | high | [2026-12-16](https://www.linkedin.com/company/voveid) | – | [not checked](https://www.instagram.com/voveid/) | – |
| Waly Cash (ex WafR) | `WAFR` | fintechs | high | [2026-09](https://www.linkedin.com/company/walycash) | [not checked](https://www.facebook.com/Wafr.maroc) | [not checked](https://www.instagram.com/wafr.app/) | – |
| Wasit | `WASIT` | fintechs | high | [2026-09](https://www.linkedin.com/company/wasit-green) | – | – | – |
| WeTamwil | `WETMWL` | fintechs | high | – | – | – | – |
| Wisapay | `WISAPY` | fintechs | high | **[2026-04](https://www.linkedin.com/company/wisapay-bnpl)** quiet | [not checked](https://www.facebook.com/people/WisaPay/61569287107451/) | [not checked](https://www.instagram.com/wisapay/) | [not checked](https://x.com/WisaPay_BNPL) |
| WOLIZ | `WOLIZ` | fintechs | high | [2026-12-10](https://www.linkedin.com/company/woliz) | [not checked](https://www.facebook.com/p/Woliz-61582023994578) | [not checked](https://www.instagram.com/wolizglobal) | – |
| Yakeey | `YAKEEY` | fintechs | high | [2026-12-16](https://www.linkedin.com/company/yakeey) | [not checked](https://www.facebook.com/Yakeey) | [not checked](https://www.instagram.com/yakeey.officiel) | [not checked](https://x.com/_Yakeey) |
| Yuna Analytics | `YUNAAN` | fintechs | high | [not checked](https://www.linkedin.com/company/yuna-analytics) | – | – | – |
| z.systems | `ZSYS` | fintechs | high | [2026-11](https://www.linkedin.com/company/zsystems1) | – | – | – |
| ZARI | `ZARI` | fintechs | high | [not checked](https://www.linkedin.com/company/zaripartners) | – | – | – |
| Zirya | `ZIRYA` | fintechs | high | [2026-11](https://www.linkedin.com/company/zirya) | – | – | – |
| Zyplow | `ZYPLOW` | fintechs | high | **[2026-04](https://www.linkedin.com/company/zyplow)** quiet | – | – | – |
| Casablanca Bourse | `CASBOU` | infrastructure | normal | [not checked](https://www.linkedin.com/company/casablancabourse) | [not checked](https://www.facebook.com/BourseDeCasablanca) | [not checked](https://www.instagram.com/bourse_de_casablanca/) | – |
| Centre Monétique Interbancaire | `CMI` | infrastructure | normal | [2026-12-10](https://www.linkedin.com/company/cmimaroc) | [not checked](https://www.facebook.com/cmi.co.ma) | [not checked](https://www.instagram.com/cmimaroc/) | – |
| Check Info (SCCI, Creditinfo Checks) | `CHKINF` | infrastructure | normal | [not checked](https://www.linkedin.com/company/checkinfo) | [not checked](https://www.facebook.com/checkinfo.ma) | [not checked](https://www.instagram.com/checkinfomaroc/) | – |
| Creditinfo Maroc (ex Experian Services) | `CRDINF` | infrastructure | normal | [not checked](https://www.linkedin.com/company/creditinfomaroc) | [not checked](https://www.facebook.com/Creditinfomorocco/) | – | – |
| HPS | `HPS` | infrastructure | normal | [not checked](https://www.linkedin.com/company/hps) | – | – | [not checked](https://x.com/HPS_worldwide) |
| M2M Group | `MMGRP` | infrastructure | normal | [2026-12-16](https://www.linkedin.com/company/m2mgroup) | [not checked](https://www.facebook.com/m2mgroupcompany) | [not checked](https://www.instagram.com/m2m_group/) | [not checked](https://x.com/M2MGroup) |
| Maroclear | `MARCLR` | infrastructure | normal | [not checked](https://www.linkedin.com/company/maroclear) | [not checked](https://www.facebook.com/p/Maroclear-100063506682731) | – | [not checked](https://x.com/maroclear_csd) |
| Quantik (D&B) | `QNTIK` | infrastructure | normal | [not checked](https://www.linkedin.com/company/quantik-dbcb) | [not checked](https://www.facebook.com/p/Quantik-Credit-Bureau-Maroc-100067873759393) | – | – |
| S2M | `S2M` | infrastructure | normal | [2026-12-10](https://www.linkedin.com/company/s2m) | – | – | [not checked](https://x.com/s2mworldwide) |
| Switch Al Maghrib | `SWAM` | infrastructure | normal | [2026-12-11](https://www.linkedin.com/company/switch-al-maghrib) | – | – | – |
| Valendir | `VALEND` | infrastructure | normal | [not checked](https://www.linkedin.com/company/valendirofficial) | – | – | – |
| AFMA Group | `AFMGRO` | insurance | normal | [not checked](https://www.linkedin.com/company/afmagroup) | [not checked](https://www.facebook.com/AfmaGroup) | [not checked](https://www.instagram.com/afma.group/) | – |
| Africa First Assist | `AFRFIR` | insurance | normal | [not checked](https://www.linkedin.com/company/saham-assistance) | [not checked](https://www.facebook.com/100057399611387) | [not checked](https://www.instagram.com/africafirstassist/) | – |
| Allianz Trade au Maroc | `ALLITM` | insurance | normal | [not checked](https://www.linkedin.com/company/eulerhermesacmar) | – | – | – |
| ASK Assurance | `ASKASS` | insurance | normal | [not checked](https://www.linkedin.com/company/ask-gras-savoye) | [not checked](https://www.facebook.com/askgsmaroc) | – | – |
| AtlantaSanad Assurance | `ATLASS` | insurance | normal | [not checked](https://www.linkedin.com/company/atlantasanad) | [not checked](https://www.facebook.com/AtlantaSanad) | [not checked](https://www.instagram.com/atlantasanad/) | – |
| Atlantic Re | `ATLRE` | insurance | normal | [not checked](https://www.linkedin.com/company/atlanticre) | – | – | – |
| AXA Assurance Maroc | `AXAASS` | insurance | normal | [not checked](https://www.linkedin.com/company/axa-assurance-maroc) | [not checked](https://www.facebook.com/AXAAssuranceMaroc) | [not checked](https://www.instagram.com/axaassurancemaroc/) | – |
| Bab Fes Assurances | `BABFES` | insurance | normal | [not checked](https://www.linkedin.com/company/bab-fes-assurances) | – | – | – |
| CAT Assurance et Réassurance | `CATASS` | insurance | normal | [not checked](https://www.linkedin.com/company/catassuranceetreassurance) | [not checked](https://www.facebook.com/CATAssuranceEtReassurance) | [not checked](https://www.instagram.com/catassuranceetreassurance/) | – |
| Epega Assurances | `EPEASS` | insurance | normal | [not checked](https://www.linkedin.com/company/epega-assurances) | – | – | – |
| MAMDA | `MAMDA` | insurance | normal | [not checked](https://www.linkedin.com/company/mamda) | [not checked](https://www.facebook.com/mutuellemamda) | [not checked](https://www.instagram.com/mamda.officiel/) | – |
| MAMDA-MCMA | `MAMMCM` | insurance | normal | [not checked](https://www.linkedin.com/company/mamda-mcma) | – | – | – |
| Maroc Assistance Internationale | `MARASS` | insurance | normal | [not checked](https://www.linkedin.com/company/maroc-assistanceinternationale) | [not checked](https://www.facebook.com/mai.assistance) | [not checked](https://www.instagram.com/marocassistance.officiel/) | – |
| MCMA | `MCMA` | insurance | normal | [not checked](https://www.linkedin.com/company/mcma) | [not checked](https://www.facebook.com/mutuellemcma) | [not checked](https://www.instagram.com/mcma.officiel/) | – |
| Phénix Assurances | `PHEASS` | insurance | normal | [not checked](https://www.linkedin.com/company/phenixassurances) | – | – | – |
| RMA - Royale Marocaine d'Assurance | `RMAROY` | insurance | normal | [not checked](https://www.linkedin.com/company/rma-assurance) | [not checked](https://www.facebook.com/royalemarocainedassurance) | [not checked](https://www.instagram.com/rma.assurance/) | – |
| SanlamAllianz Maroc | `SANMAR` | insurance | normal | [not checked](https://www.linkedin.com/company/sanlammaroc) | [not checked](https://www.facebook.com/sanlamallianzmaroc) | [not checked](https://www.instagram.com/sanlamallianz_maroc/) | – |
| Wafa Assurance | `WAFASS` | insurance | normal | [not checked](https://www.linkedin.com/company/wafa-assurance) | [not checked](https://www.facebook.com/Wafa.Assurance) | [not checked](https://www.instagram.com/wafassurance/) | – |
| Al Filahi Cash | `FILAHI` | payments | high | – | – | [not checked](https://www.instagram.com/alfilahicash/) | – |
| Attijari Payment | `ATTPAY` | payments | high | [2026-12-10](https://www.linkedin.com/company/attijaripayment) | [not checked](https://www.facebook.com/AttijariPayment) | [not checked](https://www.instagram.com/attijaripayment/) | – |
| Barid Cash | `BARCSH` | payments | high | [2026-12-16](https://www.linkedin.com/company/baridcashofficiel) | [not checked](https://www.facebook.com/baridcashofficiel) | [not checked](https://www.instagram.com/baridcashofficiel/) | – |
| Cash Plus | `CSHPLS` | payments | high | [2026-12-15](https://www.linkedin.com/company/cash-plus) | [not checked](https://www.facebook.com/Cashplusmaroc) | [not checked](https://www.instagram.com/cashplusmaroc/) | [not checked](https://x.com/CashPlusMaroc) |
| CdM Pay | `CDMPAY` | payments | high | – | – | – | – |
| Chaabi Cash | `CHBCSH` | payments | high | [2026-12-03](https://www.linkedin.com/company/chaabi-cash) | [not checked](https://www.facebook.com/chaabicashMA) | [not checked](https://www.instagram.com/chaabicash/) | – |
| Chaabi Payment | `CHBPAY` | payments | high | [2026-12-12](https://www.linkedin.com/company/chaabi-payment) | [not checked](https://www.facebook.com/61577747652468) | [not checked](https://www.instagram.com/chaabipayment/) | – |
| Chari Money | `CHARIM` | payments | high | [2026-12-10](https://www.linkedin.com/company/chari-pay) | [not checked](https://www.facebook.com/charimaroc) | [not checked](https://www.instagram.com/chari.maroc/) | [not checked](https://x.com/ChariMaroc) |
| Damane Cash | `DMNCSH` | payments | high | [2026-12-16](https://www.linkedin.com/company/damane-cash) | [not checked](https://www.facebook.com/DamanecashOfficiel) | [not checked](https://www.instagram.com/damanecash_bmcegroup/) | – |
| Damane Payment | `DMNPAY` | payments | high | – | [not checked](https://www.facebook.com/61589947897425) | [not checked](https://www.instagram.com/damanepayment/) | – |
| Espace Cash | `ESPCAS` | payments | high | **[no posts](https://www.linkedin.com/company/espace-cash)** quiet | – | – | – |
| inwi money | `INWIM` | payments | high | – | – | – | – |
| Lana Cash | `LANAC` | payments | high | [2026-12-15](https://www.linkedin.com/company/lana-cash) | [not checked](https://www.facebook.com/100066796906694) | [not checked](https://www.instagram.com/lanacash_maroc/) | – |
| M2T (Maroc Traitement de Transactions) | `MTT` | payments | high | [2026-12-03](https://www.linkedin.com/company/maroc-traitement-de-transactions) | – | – | – |
| May Cash | `MAYCSH` | payments | high | – | [not checked](https://www.facebook.com/maymounafinance) | [not checked](https://www.instagram.com/maycashofficiel/) | – |
| Maymouna Services Financiers | `MAYMNA` | payments | high | [2026-12-12](https://www.linkedin.com/company/maymouna-services-financiers) | [not checked](https://www.facebook.com/maymounafinance) | [not checked](https://www.instagram.com/maycashofficiel/) | – |
| MT Cash | `MTCSH` | payments | high | [2026-11-19](https://www.linkedin.com/company/mtcash-morocco) | – | – | – |
| NAPS | `NAPS` | payments | high | [2026-12-03](https://www.linkedin.com/company/naps-maroc-officiel) | [not checked](https://www.facebook.com/naps.maroc.officiel1) | [not checked](https://www.instagram.com/naps.maroc/) | – |
| Naps Pro | `NAPSPR` | payments | high | – | – | – | – |
| Orange Money | `ORANGE` | payments | high | – | – | – | – |
| Pay10 | `PAYTEN` | payments | high | [2026-12-16](https://www.linkedin.com/company/pay10-maroc) | [not checked](https://www.facebook.com/people/Pay10-Maroc/61592065059029/) | [not checked](https://www.instagram.com/pay10_maroc/) | – |
| Saham Paiements | `SAHAMP` | payments | high | [2026-06](https://www.linkedin.com/company/saham-paiements) | – | – | – |
| Tasshilat | `TSHLT` | payments | high | – | – | – | – |
| Transfert Express | `TRFEXP` | payments | high | – | – | – | – |
| Vantage Payment Systems (Payzone) | `VPS` | payments | high | [2026-12-16](https://www.linkedin.com/company/vantage-payment-systems) | – | – | – |
| Wafacash | `WAFCSH` | payments | high | [2026-10](https://www.linkedin.com/company/wafacash) | [not checked](https://www.facebook.com/WafacashMaroc) | [not checked](https://www.instagram.com/wafacash_officiel/) | [not checked](https://x.com/WafacashMaroc) |
| ACAPS (Autorité de Contrôle des Assurances et de la Prévoyance Sociale) | `ACAPS` | public | high | [not checked](https://www.linkedin.com/company/acaps-officiel) | [not checked](https://www.facebook.com/acapsetvous) | [not checked](https://www.instagram.com/acaps_et_vous/) | [not checked](https://x.com/ACAPS_officiel) |
| Agence de Développement du Digital | `ADD` | public | normal | [not checked](https://www.linkedin.com/company/agence-de-developpement-du-digital) | [not checked](https://www.facebook.com/ADDMorocco) | – | [not checked](https://x.com/ADD_MAROC) |
| Autorité Marocaine du Marché des Capitaux | `AMMC` | public | high | [not checked](https://www.linkedin.com/company/ammc) | [not checked](https://www.facebook.com/ammcnews) | – | [not checked](https://x.com/ammc_news) |
| Bank Al-Maghrib | `BAM` | public | high | [not checked](https://www.linkedin.com/company/bank-al-maghrib) | – | – | [not checked](https://x.com/BankAlMaghrib) |
| Barid Al-Maghrib (Poste Maroc) | `POSTE` | public | normal | [not checked](https://www.linkedin.com/company/groupe-poste-maroc) | [not checked](https://www.facebook.com/GroupeBaridAlMaghrib) | [not checked](https://www.instagram.com/baridalmaghrib.officiel/) | [not checked](https://x.com/gbaridalmaghrib) |
| Ministère de l'Économie et des Finances (DTFE) | `MEF` | public | normal | [not checked](https://www.linkedin.com/company/financesmaroc) | [not checked](https://www.facebook.com/financesmaroc) | [not checked](https://www.instagram.com/financesmaroc/) | [not checked](https://x.com/financesmaroc) |
| Ministère de la Transition Numérique et de la Réforme de l'Administration | `MTNRA` | public | normal | [not checked](https://www.linkedin.com/company/reformeadministration) | [not checked](https://www.facebook.com/Reformeadministration) | [not checked](https://www.instagram.com/ministere_tnra/) | [not checked](https://x.com/Ministere_TNRA) |
| Trésorerie Générale du Royaume | `TGR` | public | normal | [not checked](https://www.linkedin.com/company/tgrmaroc) | – | – | – |
