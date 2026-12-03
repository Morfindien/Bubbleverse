# BUBBLEVERSE — OVERLEVERING

**Q052 V159 · FORTSÆT · ACTIVE / INCONCLUSIVE · PASS_CONDITIONAL_SCOPED · READY_FOR_HANDOFF**

Matematikmotor 2.4.0 har udvidet den sammenhængende kontrol af ekspansionshastigheden H fra z=800 ned til 799. Næste motor er **Resultatindtag og routing 2.4.0**, V160.

## Oprindeligt spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

## Hvad beregningen viser

| Størrelse | Udadrettet grænse |
|---|---|
| H fra native opslag minus H fra B★, z=799–800 | [−0,0002047713382923; +0,0001414648481952] Mpc⁻¹ |
| Bredde af det signerede interval | [0,0003462361864873; 0,0003462361864874] Mpc⁻¹ |
| Signeret relativ forskel, z=799–800 | [−63,914296; +44,066616] ppm |
| Absolut relativ forskel, z=799–800 | ≤64 ppm |
| Absolut relativ forskel, z=799–810, med V157 og V155 | ≤65 ppm |

Nævneren er H fra B★ ved fysisk z. Tallene er ensartede fejlgrænser. Den faktiske fejl kan have begge fortegn. De to realiserede maksima for elektronfraktion og optisk dybde er fortsat uafgjorte.

## Metode og udførte kontroller

- V105-celle 142 leverer starttilstanden ved a=1/801. Energiloven og en positiv nedre grænse for H sikrer eksistens og entydighed af samme B★ på den nye blok. Den positive kildegren er kontrolleret. Bevis, ligninger og de eksakte forudsætninger står i PROOF_V159.md i reproduktionspakken.
- V158-auditen blev genkørt på de to oprindelige baggrundstabeller og begge kaldspor. Det udledte auditobjekt stemte felt for felt. Auditen genkørte også V157 byteidentisk.
- Begge kubiske stykker og grenene ved knude 31704 blev kontrolleret under den fastlåste afrundingskonvention. To intervalberegninger omsluttede resultatet på 2.048 lukkede delintervaller. Hver af de fine bokse lå i sin tilsvarende boks fra prøven med 512 delintervaller. Den grovere afgrænsning gav højst 67 ppm. Begge veje bruger samme energiankre og model.
- Otte native arkivposter (to RHS og to output i hver arm) ved to forskellige z gav bitidentiske H-opslag. Deres signerede absolutte og relative fejl lå i de beregnede bokse. Ved z=800 overlapper punktboksene, og V159-punktet ligger i begge tilstødende delintervallers bokse. En frisk udpakning genskabte V159-certifikatet byteidentisk.
- Ingen ny native tidsintegration eller observation indgår. Udvidelsen bruger den fastlåste kilde, samme indfangede startdata, korrekt afrundet log og den arkiverede binary64-operationsrækkefølge. Kompileringsændringer, en anden model og dynamisk fejlforplantning er uden for beviset.

## Overlevering til V160

Genkør den leverede pakke som indgangskontrol, kontrollér z=800-samlingen og registrér dækningen 799–810 én gang. Brug herefter arkivet til at identificere den første udækkede afhængighed og vælge én afgrænset opgave. Ved uoverensstemmelse registreres den første konkrete afvigelse med input og hash. Konform tid, elektronbaner og deres integrerede Thomson-dybde kræver særskilt validering. Casen kan først afgøres efter dens oprindelige kriterier.

## Journal, proveniens og aktivitet

Q052_MATEMATIK_OG_SAMLET_JOURNAL_V159.md bevarer hele V158 som præfiks og medtager den særskilte ugejournalhistorik fra den vedhæftede casejournal. Kildecommit 5a131c91d657dd9a7c6364cc45b038710f8d0d97. Parametercapture 2514e250d20c456530be63e790a079176293a87a82c927b1e748d1eec405da9b. Råarkiv run 45109440243. Reproduktion med Python 3.12.16, mpmath 1.3.0 og 240-bit dyadiske intervaller. Samme miljø er tilstrækkeligt til næste indtagskontrol. Modelvariant og ræsonneringsniveau er ikke uafhængigt verificeret. Ingen eksternt valideret JSON Schema-kontrakt er dokumenteret; den lokale overlevering er kontrolleret med parser, referencer og hashes.

86 heuristiske aktivitetspoint (24 analyse af referencefortsættelsen, 23 beregning, 8 kildeafstemning, 31 validering). 17.725 → 17.811; 189 til 18.000. Den nye dokumenterede referencefortsættelse under z=800 udløser den faglige milepæl Q052-SCI-V159-H799-CONTINUATION. SoMe og læring er klargjort og journalført under Q052-V159-H799-PUBLIC-R1. V159 er klar til manuel arkivering som nye filer i projektets rod. Ingen V159-commit eller ekstern offentliggørelse er registreret.

2026-12-02T21:36:04+01:00
