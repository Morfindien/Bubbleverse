# BUBBLEVERSE — OVERLEVERING

**Q052 V161 · FORTSÆT · ACTIVE / INCONCLUSIVE · PASS_CONDITIONAL_SCOPED · READY_FOR_HANDOFF**

Matematikmotor 2.4.0 har beregnet den signerede H-fejl på 798 ≤ z ≤ 799. På hele 798–810 er den absolutte relative fejl højst 83 ppm under de dokumenterede forudsætninger. For 799–810 gælder fortsat højst 65 ppm.

## Oprindeligt spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

## Beregnede grænser

| Størrelse | Nedre | Øvre |
|---|---:|---:|
| H fra native opslag minus H fra B★, 798–799, Mpc⁻¹ | −0,0002648038616537 | +0,0001407111991722 |
| Bredde af det signerede H-interval, Mpc⁻¹ | 0,0004055150608258 | 0,0004055150608259 |
| Signeret relativ fejl på 798–799, ppm | −82,817530 | +43,919555 |
| Signeret relativ fejl på 798–810, ppm | −82,817530 | +63,463360 |

Alle decimalgrænser er afrundet udad. Nævneren er den positive referencerate H_B★ ved fysisk z. Tallene er ydre grænser. En faktisk overskridelse af 65 ppm på den nye blok er uafgjort.

## Bevis og validering

Den positive Friedmann-gren, entydig fortsættelse og den særskilte kildebetingelse blev kontrolleret til z=798. Vi transporterede den afstemte energi fra z=800 med e′=−3X² (afledt efter ln a). Samme B★, indfangede startdata og kildecommit som i V159. PROOF_V161.md i reproduktionspakken giver beviset. Eksakte rationelle grænser, lokale fejlbudgetter og de enkelte delintervaller står i blokcertifikatet.

To intervalberegninger med forskellige splineformer og neutrinoudtryk, men fælles model og data, omslutter alle 2.048 lukkede delintervaller. Hver fin boks ligger i den tilsvarende boks fra prøven med 512 intervaller. Den grovere prøve giver højst 86 ppm. Vi kontrollerede alle tre kubikstykker 31704–31707 og begge nabogrene ved de indre knuder 31705 og 31706. Den frosne binary64-operationsrækkefølge og korrekt afrundet log indgår i fejlbudgettet.

Alle tolv arkivposter gav bitidentiske H-opslag og lå i de tilhørende absolutte og relative fejlbokse. Hver arm indeholdt fire RHS-kald og to outputposter ved tre rødforskydninger. Ved z=799 ligger V161-punktet i begge nabocellers bokse og overlapper V159-punktet for begge fejlmål. V160-auditen blev genkørt fra råtabeller og kaldspor og gav samme auditobjekt. En frisk udpakning genskabte V161-certifikatet byteidentisk. Ingen ny native tidsintegration eller astronomiske observationer indgår.

## Beslutning og næste motor

De realiserede maksima for elektronfraktion og Thomson-optisk dybde står åbne. **Resultatindtag og routing 2.4.0 → V162.** Genkør V161 som indgangskontrol, efterprøv z=799-samlingen og den nye samlede grænse, registrér V161 én gang og identificér den første udækkede afhængighed med én konkret opgave. Ved konflikt dokumenteres første reproducerbare afvigelse og dens kilder. Stop ved afsluttet indtag og én begrundet routing.

## Aktivitet og arkivering

V160-total 17.858. V161 tilføjer 78 heuristiske aktivitetspoint (18 analyse af anker og domæne, 21 beregning, 7 kildeafstemning, 32 validering). Samlet **17.936**, med 64 til 18.000. Den større dækkede strækning og ændrede fælles øvre grænse udløser forskningsmilepæl Q052-SCI-V161-H798-BOUND. Formidlingen er klargjort under Q052-V161-H798-PUBLIC-R1 og journalført. Journalen bevarer hele V160 som byteidentisk præfiks.

Miljø: Python 3.12 og mpmath 1.3.0 med 240-bit dyadiske intervaller og mpmath.iv ved 95 decimalers præcision. Samme miljø kan bruges til V162. Modelvariant og ræsonneringsniveau er ikke uafhængigt verificeret. Handoffet følger den lokalt kontrollerede kontrakt fra V159. V161-filerne er klar til manuel arkivering som nye filer i projektets rod. V160-opgaven og evidensen matcher Git-blobs på den kontrollerede revision. [GitHub-base](https://github.com/Morfindien/Bubbleverse/tree/00f1a54a06ae5d8ffde7f186f47c8672c6076447) · [Målearkiv](https://github.com/Morfindien/Bubbleverse/actions/runs/45109440243)

Kørt 2026-12-03T01:51:45+00:00 UTC.
