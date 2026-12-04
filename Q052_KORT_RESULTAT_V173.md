# Q052 V173 · Tidsfejlen ændrer ikke fortegnet i de to første celler

**FORTSÆT · næste motor er Resultatindtag og routing 2.4.0 til V174.** Den samlede parrede fejl er nu afgrænset for det ideelle integral af de arkiverede kubiske kurver på 42 intervaller fra z=810 til z≈789,285. Fortegnet angiver arkiveret minus reference, begge beregnet som L−R.

| Område | Signeret fejl i dimensionsløs Thomson-optisk dybde |
|---|---:|
| Første celle, række 4860 | [−7,598 × 10⁻⁹, −7,345 × 10⁻⁹] |
| Anden celle, række 4859 | [+2,070 × 10⁻⁹, +3,076 × 10⁻⁹] |
| Sum efter to celler | [−5,527 × 10⁻⁹, −4,270 × 10⁻⁹] |
| Sum efter 42 celler | [−1,743 × 10⁻⁷, +5,960 × 10⁻⁷] |

Alle viste intervaller er afrundet udad. For de øvrige 40 enkeltceller og for alle summer fra og med tredje celle er nul tilladt. På dette net er den største absolutte enkeltcellefejl mellem 7,345 × 10⁻⁹ og 1,905 × 10⁻⁸. For de 42 summer fra startpunktet ligger den største absolutte fejl mellem 7,345 × 10⁻⁹ og 5,960 × 10⁻⁷. Række 4860 giver begge nedre grænser. Rækkerne 4857 og 4819 giver de to øvre grænser. Det faktiske maksimumsted er uafgjort.

## Beregning og afgrænsning

Vi gangede den eksakte arkiverede tidsafstand med middelrateforskellen og trak det kildebaserede parintegral over de samme rødforskydninger fra. Sæt m=A_L−A_R. Den direkte form T=h_native·m−I* er identisk med T=(h_native−h*)m+(h*·m−I*). Dermed falder det fælles h*·m bort før intervalberegningen. For den første celle starter den arkiverede tidsafstand ved η(810) inde i kubikken. Vi kontrollerede, at begge arme anvender samme tidsafstand.

Den direkte indhylling lå inden i summen af V169’s tidsboks og V171’s profilboks i alle 42 celler. I 41 celler gav den en streng indsnævring på mindst én side. Alle 42 præfikser blev også afstemt ved først at summere armene og kildeintervallerne hver for sig. Certifikatet angiver de eksakte rationelle ender, deres udadrettede decimaler, fortegn og maksimumsgrænser.

Resultatet gælder den samme antagne fælles baggrund B★ og de matchede starttilstande. V171’s kildeintegraler og V169’s arkiverede middelrater indgår som dokumenterede input. V173 omfatter de ideelle kubikintegraler. Sammenligningen med værdier returneret af simulationens flydende kommaberegning, hele det kontinuerte domæne og begge realiserede Q052-suprema står åbne.

## Reproduktion og næste afgørelse

V172’s fem projektfiler matchede de fastlåste GitHub-blobs. Handoff, manifest, inputhashes og den komplette journal blev kontrolleret. En frisk udpakning af Q052_REPRODUKTION_V173.zip genskabte både det medfølgende V171-resultat og V173-certifikatet byte for byte. En separat kontrol genberegnede begge armes summer, ender og decimalafrunding. Udpak pakken og kør `python -I verify_delivery.py` med aktive assertions. Certifikatets SHA-256 er `aec0c13d26b24f3a081db50092f5e00f01ba2a7be4c91b5f11f3c1260f8f890b`. Ingen ny native simulering eller observation.

Resultatindtag og routing 2.4.0 skal efterprøve beregningen, registrere resultatet én gang og afklare, hvilke arkiverede returnerede værdier der kan sammenholdes med de ideelle integraler ved samme anker og endepunkter. Stop efter indtagsbeslutningen og én begrundet routing.

## Oprindeligt spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

Arbejdsskønnet er 63 point, samlet 18.614 og 386 til 19.000. Den faglige milepæl udløste SoMe-pakken. Journalen indeholder hele V172 og det nye V173-afsnit. Filerne er klar til manuel GitHub-upload. [Anvendt projektversion](https://github.com/Morfindien/Bubbleverse/tree/950ffb30aacc8c5a1a3cc6525762e7e797c973f0)
