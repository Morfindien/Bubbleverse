# BUBBLEVERSE — OVERLEVERING

**Q052 V163 · FORTSÆT · ACTIVE / INCONCLUSIVE · PASS_CONDITIONAL_SCOPED · READY_FOR_HANDOFF**

Matematikmotor 2.4.0 udvider det sammenhængende certifikat til 790 ≤ z ≤ 810. Den absolutte relative fejl på dette område er højst **239 ppm** i den fastlåste simulation.

## Oprindeligt spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

## Beregnede grænser

| Domæne og størrelse | Nedre grænse | Øvre grænse |
|---|---:|---:|
| Native H minus reference-H ved 790–798, Mpc⁻¹ | −0,0007495846725535 | +0,0001493382877002 |
| Bredde af dette interval, Mpc⁻¹ | 0,0008989229602535 | 0,0008989229602536 |
| Signeret relativ fejl ved 790–798, ppm | −238,236720 | +46,705801 |
| Bredde af det relative interval ved 790–798, ppm | 284,942520 | 284,942521 |
| Signeret relativ fejl ved 790–810, ppm | −238,236720 | +63,463360 |

Afrunding er udad. Vi dividerer den signerede H-forskel med den positive referencerate H_B★ ved samme fysiske rødforskydning. De tidligere absolutte relative grænser på 83 ppm for 790–810 og 65 ppm for 799–810 gælder stadig. Den realiserede maksimale opslagsfejl er uafgjort.

## Bevis og validering

Fra den afstemte energi ved z=800 transporterede vi et interval med e′=−3X², hvor den afledte er efter ln a. Vi kontrollerede den positive Friedmann-gren, entydig fortsættelse og den særskilte kildebetingelse til z=790 for samme baggrund B★. PROOF_V163.md dokumenterer uligheder, kilde- og domæneforudsætninger. Certifikatet giver de eksakte rationelle grænser.

To intervalberegninger med fælles model og data, forskellig splineform og omarrangeret neutrinoudtryk afgrænsede alle 4.096 lukkede delintervaller. Hver fin boks ligger i sin tilsvarende boks fra prøven med 1.024 intervaller. Den grovere prøve giver højst 250 ppm. Vi kontrollerede alle 13 kubikstykker mellem rækkerne 31706 og 31719 og begge sider af de 12 indre knuder. Beregningen omfatter afrundet logkoordinat og den frosne binary64-operationsrækkefølge.

Alle 74 arkivposter gav bitidentiske H-opslag og lå i de beregnede fejlbokse. Arm L har 22 kald til differentialligningens højreside og 16 outputposter, arm R har 20 og 16. Ved z=798 ligger V163-punktboksen i begge nabocellers bokse og overlapper V161-punktboksen for begge fejlmål. V162-auditen blev genkørt fra råtabeller og kaldspor og gav samme auditobjekt. En frisk udpakning genskabte V163-certifikatet byte for byte. Antal nye native tidsintegrationer og astronomiske observationer i kørslen er nul.

Selv ved det enkelte punkt z=790 spænder den relative punktboks fra −234,325 til +41,613 ppm afrundet udad. Opdeling i finere celler kan derfor kun fjerne en del af usikkerheden ved denne metode. En strammere referenceintegration kan blive nødvendig, hvis et senere fejlbudget kræver det.

## Beslutning og næste motor

**FORTSÆT. Resultatindtag og routing 2.4.0 → V164.** Genkør V163, verificér samlingen ved z=798 og den nye samlede grænse, registrér V163 én gang og identificér den første materielle åbne afhængighed med én konkret opgave. Dokumentér den første reproducerbare afvigelse, hvis et tjek fejler. Stop efter indtag og én begrundet routing. De realiserede maksimumforskelle for elektronfraktion og Thomson-optisk dybde står åbne.

## Aktivitet og arkivering

V162-total 17.985. V163 tilføjer 92 heuristiske aktivitetspoint (23 analyse af reference og domæne, 26 beregning, 8 kildeafstemning, 35 validering). Samlet **18.077** med 923 til 19.000. Forskningsmilepæl Q052-SCI-V163-H790-BOUND og pointmilepæl Q052-POINT-18000 deler formidlingspakken Q052-V163-H790-PUBLIC-R1. Den komplette tekst og læringsforklaring er journalført. Hele V162-journalen er bevaret byte for byte som præfiks.

Miljøet er Python 3.12 og mpmath 1.3.0 med 240-bit dyadiske intervaller og mpmath.iv ved 95 decimaler. Handoffet følger den lokalt kontrollerede V161-kontrakt. De nye V163-filer er klar til manuel arkivering. V162-opgaven og evidensen matcher Git-blobs på den kontrollerede revision. [GitHub-base](https://github.com/Morfindien/Bubbleverse/tree/9be465baec716eec9589046fa45f418286852819) · [Målearkiv](https://github.com/Morfindien/Bubbleverse/actions/runs/45109440243)

Kørt 2026-12-03T07:38:43+00:00 UTC.

## Formidling og læring · Q052-V163-H790-PUBLIC-R1

### SOME_UPDATE.md

How accurate is the expansion-rate lookup in one fixed cosmology simulation? Q052 V163 extends the check down to redshift 790. Together with the V162 record, it gives a 239 ppm upper bound through redshift 810. The next step is to reproduce the certificate before using it to study electrons and light scattering.

### FACEBOOK.txt

What happens between the rows of a cosmic expansion table? We checked every point on a new stretch. In one simulation, the lookup stays within 239 parts per million of the model reference across redshifts 790–810. The actual error may be smaller.

### LINKEDIN.txt

Q052 extends its expansion-rate lookup check to redshift 790. Interval arithmetic covers 4,096 subintervals on the new block, and all 74 archived calls replayed exactly. The bound is 239 ppm across 790–810. The tighter 83 ppm bound still applies across 798–810.

### X.txt

One simulation, three upper bounds on expansion-rate lookup error: 239 ppm at redshifts 790–810, 83 ppm at 798–810 and 65 ppm at 799–810. The effect on electrons and scattering remains open.

### SHORT_FORM_SCRIPT.txt

How accurate is a table between its entries? We checked every redshift from 790 to 798 in one simulation. Across the wider range from 790 to 810, the expansion-rate lookup stays within 239 parts per million of the model reference. Its effect on light scattering is still open.

### VIDEO_PROMPT.txt

Vertical 9:16. Open on two table rows and sketch the curve between them. Cut to three nested redshift brackets labelled 790–810 ≤239 ppm, 798–810 ≤83 ppm and 799–810 ≤65 ppm. Keep “One fixed simulation” on screen. Close on “Light scattering remains open”. Caption the following narration verbatim. How accurate is a table between its entries? We checked every redshift from 790 to 798 in one simulation. Across the wider range from 790 to 810, the expansion-rate lookup stays within 239 parts per million of the model reference. Its effect on light scattering is still open.

### IMAGE_PROMPT.txt

Square editorial diagram with three nested brackets on one redshift axis. Label 790–810 “≤239 ppm”, 798–810 “≤83 ppm” and 799–810 “≤65 ppm”. Title it “How accurate is the expansion-rate lookup?” Add “Upper bounds in one fixed simulation”. Use no observational data points.

### YOUTUBE_TITLE.txt

How accurate is a cosmic expansion table between rows?

### YOUTUBE_DESCRIPTION.txt

A check covering every point gives a 239 ppm upper bound on expansion-rate lookup error across redshifts 790–810 in one fixed simulation.

### YOUTUBE_TAGS.txt

redshift, cosmic expansion, cosmology, numerical methods, Bubbleverse

### TIKTOK_DESCRIPTION.txt

Can a simulation check every gap in a table? This one comes with a 239 ppm upper bound. #Cosmology #NumericalMethods

### REELS_DESCRIPTION.txt

Between the rows of a cosmic expansion table, how large could the error be? Follow the brackets for one fixed simulation.

### LINKEDIN_VIDEO_DESCRIPTION.txt

A visual guide to the 239 ppm upper bound and the tighter limits on shorter redshift intervals in Q052.

### X_VIDEO_DESCRIPTION.txt

Three nested intervals show how precisely one simulation’s expansion lookup can be bounded.

### LEARNING_DA.txt

Forestil dig en tabel, der fortæller et program, hvor hurtigt universet udvider sig i en bestemt simulation. Programmet skal også bruge værdier mellem rækkerne. Her beregner det en glat kurve mellem de gemte tal. Vi lod modellens ligninger afgrænse, hvilke værdier ekspansionshastigheden kan have, og sammenlignede kurven med det interval. Ved at dele strækningen fra rødforskydning 790 til 798 i 4.096 dele kunne vi kontrollere alle mellempunkter og tage højde for computerens afrunding. De 74 gemte opslag gav desuden præcis de samme tal ved genafspilning. På hele strækningen fra 790 til 810 er den relative fejl højst 239 milliontedele. Tættere på vores kendte udgangspunkt kan vi sætte en strammere grænse. En bredere grænse længere væk fortæller, hvor meget usikkerhed beviset tillader. Den faktiske fejl kan være mindre. For at sige noget tilsvarende om lysets spredning skal vi også følge, hvordan usikkerheden påvirker antallet af frie elektroner langs beregningen.
