# Q052 V172 · Profilbidraget er verificeret

**FORTSÆT.** V171 er optaget én gang. Teknisk status er PASS_CONDITIONAL_SCOPED. Q052 er fortsat åben. Næste motor er **Matematikmotor 2.4.0 til V173**.

| Område | Signeret profilbidrag i optisk dybde |
|---|---:|
| Første celle, række 4860 | [−7,597 × 10⁻⁹, −7,346 × 10⁻⁹] |
| Anden celle, række 4859 | [+2,072 × 10⁻⁹, +3,074 × 10⁻⁹] |
| Sum efter to celler | [−5,524 × 10⁻⁹, −4,272 × 10⁻⁹] |
| Sum efter alle 42 celler | [−1,742 × 10⁻⁷, +5,960 × 10⁻⁷] |

Tallene er udadrettede og dimensionsløse. Første celle er negativ og anden positiv. De første to summer fra z=810 er begge negative. De resterende 40 celler og summer indeholder nul. Fortegnet for hele blokken er uafgjort. Det absolutte celleloft er 1,905 × 10⁻⁸ ved række 4857. Det absolutte præfiksloft er 5,960 × 10⁻⁷ ved række 4819.

## Kontroller og forudsætninger

En frisk udpakning genskabte V171-certifikatet byte for byte. En særskilt rational kontrol afstemte alle 42 cellesummer, de signerede ender, afrundingen og de to maksimummer. Det oprindelige z=810-par, de nøjagtige cellegrænser og den arkiverede CLASS-opacitetslov blev kontrolleret i reproduktionen. V97’s bevis dækker transportstrækningen frem til piloten. Gevinsten i selve pilotintegralet er kun dokumenteret inden for pilotens domæne. V171 kombinerer de første to cellers V52/V54-paneler fra V66 med V97-barrieren på resten af blokken. Præmisserne om fælles B★ og matchede starttilstande gælder. Fortegnene beskriver differensen arkiveret minus kilde efter dannelse af L−R. Alle summer ender ved arkiverede knuder.

V171-journalen, handoffet, certifikatet og det korte resultat matcher fire GitHub-blobs. V171-reproduktionspakken blev hashverificeret fra den bevarede lokale fil. Den kunne ikke hentes ved roden af det kontrollerede commit. Reproduktion med `python -I verify_delivery.py` fra den eksakte V171-pakke. Se kilde- og filhashes i evidensfilen. [Kontrolleret GitHub-version](https://github.com/Morfindien/Bubbleverse/tree/547b49e5eb25976bbe7e59d7b05135c078b99ec2)

## Oprindeligt spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

## Én næste opgave

V173 skal teste den samlede parrede fejl pr. celle og ved de 42 præfiksendepunkter. Sæt m til forskellen mellem de arkiverede middelrater. Beregn den eksakte arkiverede tilvækst h_native·m og træk intervallet for kildeintegralet I* fra. Den direkte form fjerner h* som separat fejlled, fordi den samme referencetid indgår med modsat fortegn i profil- og tidsleddet. Kontrollér enigheden med summen af V169 og V171. Den samlede parrede fejl, de realiserede globale suprema og den fulde Q051-sammenligning står åbne ved V172.

## Journal, point og drift

Journalen bevarer hele V171 byte for byte og tilføjer det verificerede indtag og ét valg af næste opgave. Nøgle `Q052-V172-INGEST-20ceb2c09470e5be33e40d986f568b3af6aa852a4b4ff4ec62a5f6638b53af3a`. Heuristisk arbejdsskøn 42 point, samlet 18.551 og 449 til næste tærskel. V171's faglige milepæl, publikationstekst og læringsforklaring er bevaret. V172 efterprøvede et eksisterende resultat og udløste ingen ny pakke. Ekstern publicering er ubekræftet.

De fem V172-filer er klargjort til manuel tilføjelse som nye versionsfiler ved projektets rod. V171-pakken forbliver en arkivafhængighed. Handoff og filplaceringer fremgår af [manifestet](Q052_OUTPUT_MANIFEST_V172.json).
