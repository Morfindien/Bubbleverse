# Q052 V162 · V161 genkørt og registreret

**FORTSÆT · ACTIVE · INCONCLUSIVE.** Resultatindtag 2.4.0 accepterer V161 under certifikatets forudsætninger. På 798–810 er den relative H-fejl højst 83 ppm i absolut værdi. Den signerede grænse er −82,8175296095 til +63,4633591546 ppm, afrundet udad. På 799–810 gælder 65 ppm. Om den faktiske fejl overstiger 65 ppm på den nyeste blok er stadig åbent.

## Oprindeligt spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

## Udførte kontroller

- Handoffets fingeraftryk, seks filreferencer og alle 18 manifestposter i reproduktionspakken stemte. En genkørsel fra en frisk udpakning genskabte V161-certifikatet byte for byte.
- De fire certifikater dækker 5.376 lukkede delintervaller. Ved z=799 ligger V161’s punktindeslutninger i begge nabobokse, og de overlapper V159’s punktindeslutninger for både signeret absolut og relativ fejl. Samlingerne ved z=800 og z≈809,8167709474 blev også kontrolleret. Omregningen til ppm bruger samme positive referencenævner H_B★.
- Råtabeller og kaldspor matcher de allerede verificerede filhashes. Alle 12 V161-poster blev genudtrukket og afstemt. Genkørslen bruger V161’s eksisterende verifieringskode og fastlåste data. Ingen ny native tidsintegration indgår.
- Indtaget er anvendt én gang med nøglen `Q052-V162-INGEST-0cce3a9b8cdb7acb9f06d9d44e6d27596bfc78f4dd53153c6bc16b9028a2c450`. De fire V161-Git-blobs for handoff, certifikat, rapport og journal matcher den observerede revision. ZIP-filen er den oprindelige version fra filleverancen.

## Næste motor og opgave

**Matematikmotor 2.4.0 → V163.** Første udækkede H-afhængighed ligger umiddelbart under z=798. Den næste opgave dækker én samlet blok fra 790 til 798, fordi begge armes identiske baggrundsrækker dækker den, og kaldsporene giver kontrolpunkter gennem blokken. Der er 13 kubiske stykker med kernerækker 31706–31719 og ydre rækker 31705 og 31720. Arm L har 22 RHS-kald og 16 outputposter ved 19 forskellige z. Arm R har 20 RHS-kald og 16 outputposter ved 18 forskellige z.

Fortsæt samme B★ fra det afstemte anker ved z=800. Bevis, at den positive gren med kildens øvrige betingelser holder frem til z=790, og afgræns den signerede H-fejl på hele blokken. Brug udadrettede intervaller, kontroller programafrundingen i hver kubik, genafspil arkivposterne og afstem samlingen ved z=798. Rapportér den resulterende grænse og dens bredde. Hvis den transporterede reference bliver for bred til at understøtte et senere fejlbudget, skal bredden markeres som en begrænsning med dokumenteret årsag. H-opgaven fastlægger et input til fejlforplantningen. Konform tid, elektronbaner og Thomson-dybde kræver særskilt validering. De to realiserede maksima er uafgjorte.

## Aktivitet og arkivering

49 estimerede aktivitetspoint (13 analyse, 10 beregning, 8 kildeafstemning, 18 validering). Samlet **17.985**, med **15** til 18.000. V162 verificerer den allerede formidlede V161-milepæl og fastlægger næste testgrundlag. Der udløses ingen ny pakke. V161-journalen, inklusive SoMe og læring, er bevaret byte for byte som præfiks.

Kør under Python 3.12.16 og mpmath 1.3.0 med assertions aktiveret.

```text
python q052_audit_v162.py INPUT_V161 ARKIVER_V161 Q052_SEGMENTCERTIFIKAT_V155.json RAW_V152 AUDIT_V162.json
```

INPUT_V161 indeholder det oprindelige V161-handoff, blokcertifikatet, den korte rapport, journalen og V160-evidensfilen. ARKIVER_V161 indeholder V161-reproduktionspakken, SoMe-ZIP og SoMe-tekstfilen. RAW_V152 indeholder `measured/L` og `measured/R`. Sammenlign det genererede auditobjekt med `coverage_audit` i Q052_EVIDENS_V162.json. V162-filerne er klargjort under nye navne i projektets rod. GitHub-arkivering af V162 afventer. [GitHub-base](https://github.com/Morfindien/Bubbleverse/tree/2616605f98b08bd985e32d734f1d30eaf1728cf1) · [Målearkiv](https://github.com/Morfindien/Bubbleverse/actions/runs/45109440243)

Kørt 2026-12-03T08:09:38+01:00 (Europe/Copenhagen).
