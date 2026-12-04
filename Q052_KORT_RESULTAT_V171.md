# Q052 V171 · Modsat fortegn i to naboceller

**FORTSÆT.** På samme fastlåste baggrund B★ og med de matchede starttilstande er det parrede profilbidrag afgrænset for alle 42 celler fra z=810 til z≈789,285. Fortegnet er arkiveret minus kildereference, først efter at L−R er dannet i begge. Enheden er dimensionsløs Thomson-optisk dybde.

| Område | Signeret interval, afrundet udad |
|---|---:|
| Første celle, række 4860 | [−7,597 × 10⁻⁹, −7,346 × 10⁻⁹] |
| Anden celle, række 4859 | [+2,072 × 10⁻⁹, +3,074 × 10⁻⁹] |
| Hele blokken, 42 celler | [−1,742 × 10⁻⁷, +5,960 × 10⁻⁷] |

De to første celler er de eneste med afgjort individuelt fortegn i dette certifikat. De første to summer fra starten er begge negative. Alle senere summer indeholder nul. Største absolutte celleloft er 1,905 × 10⁻⁸ ved række 4857. Største absolutte præfiksloft er 5,960 × 10⁻⁷ ved række 4819. Et loft er en garanteret ydergrænse under de anførte præmisser. Tallene er ikke målinger af den realiserede fejl.

## Beregning og evidens

For hver celle brugte vi den fælles positive referencetid h* og dannede P=h*(A_L−A_R)−I*, hvor I* er kildens parrede optiske integral over de samme z-endepunkter. kildens spredningsrate har formen K(1+z)²Δx_e med K=nH₀σ_T Mpc_m. Tre fastlåste CLASS-kildefiler, nH₀ og parameterflaget for konstante naturkonstanter blev kontrolleret. De oprindelige z=810-kvitteringer fra V149 identificerer L med q≈10⁻⁶ i binary64 og R med q=0. Den analytiske reference bruger q=1/10⁶.

V66-kvitteringen indeholder 128 mindre kildeintervaller fra V52/V54 til de to første celler, også ved den beskårne start. På de øvrige 40 celler dækker V97’s bevis for q/2 ≤ Δx_e ≤ q både transportstrækningen og den relevante del af piloten. V105-arkivet leverer originalkvitteringerne. Pilotens tidligere integralværdi blev ikke ekstrapoleret. Antagelserne om B★ og kildebanerne er videreført fra beviserne.

To indhyllinger blev skåret sammen. Den ene integrerer kildebidraget med historiske grænser for K/H. Den anden indhegner middelforskellen i rater og ganger med samme positive referencetid. Begge bruger eksakte brøker og konservativ intervaladdition. V167 giver h* gennem h_native−d, V169 de native middelrater. Det fulde regnskab indeholder også V169’s tidsbidrag. V171 stopper ved profilbidraget. Hverken forløbet mellem præfiksendepunkterne, hele z-domænet eller Q052’s realiserede suprema er afgjort.

## Udførte kontroller og reproduktion

V170-handoffets fingeraftryk og referencer, tre GitHub-blobs, V149-armenes manifesthashes, det historiske optiske normaliseringsled, fælles net, fortegn, nøjagtig paneldækning og alle 42 præfikssummer blev kontrolleret. V169-replay bestod igen. Frisk udpakning af Q052_REPRODUKTION_V171.zip og `python -I verify_delivery.py` genskabte V171-certifikatet byte for byte. Ingen ny native simulering eller observation. Arkivet indeholder bevis, kode, kildefiler og input. Certifikatets SHA-256 er `20ceb2c09470e5be33e40d986f568b3af6aa852a4b4ff4ec62a5f6638b53af3a`.

## Oprindeligt spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

## Næste motor og journal

**Resultatindtag og routing 2.4.0 til V172.** Kontrollér fortegn, fælles referencetid, certifikat og hele journalpræfikset. Optag resultatet én gang, og vælg derefter én opgave for det samlede parrede fejlregnskab på samme celler. Brug sammenhængen mellem tids- og profilbidragene ved en eventuel kombination. Stop efter indtagsbeslutningen og én begrundet routing.

Teknisk status PASS for denne betingede afgrænsning, videnskabelig status INCONCLUSIVE for Q052. Arbejdsskøn 76 point, samlet 18.509 og 491 fra 19.000. Den faglige milepæl udløste SoMe-pakken. Journalen bevarer V170 ordret og har fået én tilføjelse. V171 er klargjort til manuel GitHub-upload. SoMe-teksterne er klargjort til publicering.

[Projektets anvendte commit](https://github.com/Morfindien/Bubbleverse/tree/2ea30f24d0b91713acf624ba21f831a991cc2dd3) · [CLASS-kildens opacitetslov](https://github.com/mwt5345/class_ede/blob/5a131c91d657dd9a7c6364cc45b038710f8d0d97/source/thermodynamics.c#L3000-L3002)
