# Q052 V194 · Kontrol af den samlede forskel efter tolv intervaller

**V193 er godkendt under de angivne forudsætninger.** Ved hvert af de første tolv gemte slutpunkter ligger den akkumulerede ændring i forskellen i Thomson-optisk dybde over kildereferencens bidrag. Efter tolv intervaller er forskellen mindst **3,12548 × 10⁻¹⁰**. Bidraget fra interval 12 alene kan have begge fortegn. Q052 er fortsat åben.

2026-12-19T18:31:57+01:00 · LOCAL-Q052-NATIVE-REALIZATION-CERTIFICATION-V1  
Q052-V194-INGEST-5d7c9a5ac8e7656b97888291f5ee8f7067aac4e8e9852f952e3d4be76ba53e41

| Felt | Status |
|---|---|
| Q052 | ACTIVE · INCONCLUSIVE · CONTINUE |
| Resultatindtag 2.4.0 | PASS_CONDITIONAL_SCOPED · INGESTED_ONCE |
| Overlevering | READY_FOR_HANDOFF · Matematikmotor 2.4.0 · V195 forberedt |
| Datagrundlag | V193 og arkiverede kilder · ingen ny simulering eller observation |

## Hvad summerne måler

Vi fastholder hillipop-ede_n3, q = 10⁻⁶ i L og 0 i R, fælles tilladt B★ med voksende H(z) og matchede starttilstande ved z = 810. Sæt Pᵢ = τ_L,i − τ_R,i. Vi måler D₁₂ = P₄₈₆₀ − P₄₈₄₈ i de gemte historikker. I₁₂ er integralet af kildens rateforskel i stigende z fra ca. 803,7125 til 809,6825. Alle tolv summer starter ved 4860 og deler data. De giver hverken tolv uafhængige forsøg eller et fortegn for alle enkeltbidrag.

| Dimensionsløs størrelse | Værdi |
|---|---:|
| D₁₂ | 4036036685 / 9007199254740992 |
| Fastholdt loft for første interval | ≈ 3,8398048683 × 10⁻⁸ |
| Fastholdt loft for interval 12 | ≈ 3,6346311335 × 10⁻⁸ |
| Tidligere U₁₁ | ≈ 4,1206822307 × 10⁻⁷ |
| Streng øvre tærskel for U₁₁ | ≈ 4,1174377426 × 10⁻⁷ |
| Nyt U₁₁ | ≈ 4,1143122547 × 10⁻⁷ |
| Nyt U₁₂ | ≈ 4,4777753681 × 10⁻⁷ |
| D₁₂ − I₁₂, afrundet udad | **[+3,12548 × 10⁻¹⁰, +1,98121 × 10⁻⁷]** |
| Interval 12 alene, afrundet udad | [−5,40462 × 10⁻¹⁰, +1,65896 × 10⁻⁸] |

V191 og V192 lod U₁₁ stå fast. Dengang manglede der ca. 3,24449 × 10⁻¹⁰ for at nå nul. V193 sænkede U₁₁ med ca. 6,36998 × 10⁻¹⁰ ved at skærpe intervallerne 2–11. De samme gemte data giver derfor en positiv nedre grænse med de nye lofter. Ved indgangen til interval 12 er det sikrede underskud ca. 5,54303 × 10⁻⁸ mod det krævede 5,26751 × 10⁻⁸. V191’s loft og udgangsgrænser kan videreføres.

## Kontrol af alle ti ændringer

Reduktion er forskellen mellem det gamle og det nye loft i den enkelte række. Sidste kolonne er en nedre grænse for hele summen fra 4860 til rækken. Tal i tabellen er afrundet til nærmeste viste decimal. Afgørelsen bruger eksakte brøker i evidensfilen.

| Interval | Række | Reduktion × 10¹² | Samlet nedre grænse × 10⁹ |
|---:|---:|---:|---:|
| 2 | 4858 | 16,290850 | 2,146956 |
| 3 | 4857 | 26,786918 | 2,445822 |
| 4 | 4856 | 37,418121 | 2,441460 |
| 5 | 4855 | 48,255122 | 2,419105 |
| 6 | 4854 | 58,936191 | 2,320302 |
| 7 | 4853 | 69,453803 | 2,130127 |
| 8 | 4852 | 79,812750 | 1,881740 |
| 9 | 4851 | 90,015959 | 1,587671 |
| 10 | 4850 | 100,067978 | 1,239189 |
| 11 | 4849 | 109,959910 | 0,853010 |

1. **Afstamning.** De tre V193-bilag og indtagsmotoren matcher arkivet. Alle otte registrerede input og seks output er kontrolleret. De to historikker svarer byte for byte til V36. Vi fulgte V62-post 0–9 i begge arme frem til post 10 og kontrollerede fælles koordinater, sammenføjning og betingelserne for SWIFT og J < 0,01.
2. **Tid og rater.** Vi trak V167’s fortegnede tidsfejl fra de gemte tidsforskelle, sammenholdt med V66, V173 og V175 og kontrollerede nabogrænser for Δz/T samt omregningen med c/Mpc. Fortegnet af N − kD med positiv nævner gav en separat kontrol af rategrænserne med 5 × 9 × 32 hjørner pr. celle, i alt 14.400. MPFR 4.2.1 blev brugt med rettet afrunding.
3. **Kontakt.** Den nedre grænse for h og hældningen β blev kontrolleret med nedrunding til henholdsvis 15 og 12 decimaler. Vi fulgte underskuddet fra indgang til udgang med S = s₀ + 5,6 × 10⁻⁹. Den strenge kontaktulighed holder også, når det positive kvadratled bevares.
4. **Alternativ integration.** Sæt y = b − z, ℓ = b − a og g(y) = Cₘₐₓ(1+b−y)²(q−s₀−βy/(1+b)). Vægten w = 1/H ligger i [p₀,p₁] og har samlet masse højst T. Den akkumulerede vægt er højst Wₘₐₓ(y) = min(p₁y, T−p₀(ℓ−y)). Da g er positiv og aftagende, giver delvis integration loftet g(ℓ)T + ∫₀^ℓ (−g′)Wₘₐₓ dy. Eksakte polynomiemomenter gav samme ti lofter som V193 efter oprunding til 26 decimaler.
5. **Kontrol uden skæringspunkt.** Konveksitet giver loftet p₀ℓ[g(0)+g(ℓ)]/2 + (T−p₀ℓ)g(0). Her dækkes grundvægten med korden og resten med maksimum. Selv dette løsere loft giver en samlet nedre grænse på mindst **3,11464 × 10⁻¹⁰**. Den rene genkørsel genskabte både V193-resultatet og V194-kvitteringen byte for byte. Metoderne deler fysiske input.

## Afgrænsning og næste test

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

En fuld valideret bane, de realiserede kontinuerte maksima for |Δxₑ| og |Δτₜ| og sammenligningen med Q051 mangler. Ved z = 810 findes ingen direkte eksporteret optisk dybde. Den fælles baggrund og tilhørsforholdet til den tilladte klasse er fortsat forudsætninger. W51-M1 indgår ikke i afgørelsen. T03 og T04 står åbne. Kontrollen siger intet nyt om observationer eller om hele banen.

**V195 er forberedt.** Test summen efter 13 hele intervaller fra 4860 til 4847 med U₁₂ fra V194 fastholdt. Udled en valideret øvre grænse for kildebidraget i interval 13. Sammenhold den med den eksakte tærskel og oplys også det isolerede interval. Fasthold de tolv grænser og brug udgangen ved 4848 fra V191. V175’s oprindelige loft for interval 13 skal reduceres med mere end ca. 2,57595 × 10⁻⁹ for at bevise positivitet med fast U₁₂. Opgaven indeholder den eksakte tærskel. Ved manglende afgørelse angives restgab og begrænsende ulighed. Stop ved første brudte forudsætning eller efter dette ene slutpunkt. Der er ikke kørt V195.

## Filer og bogføring

Q052_INGESTION_OG_SAMLET_JOURNAL_V194.md bevarer hele V193. Q052_EVIDENS_V194.json indeholder brøker og kilder. Q052_KONTROLGRUNDLAG_V194.zip indeholder arkivet, beregningskode og motor. Kør bash replay194.sh i den udpakkede mappe. Q052_MATEMATIKOPGAVE_V194.json er næste opgave. Q052_OUTPUT_MANIFEST_V194.json indeholder kontrolsummer og forslag til upload.

Ved GitHub main 389c597fe5d6368426994f738406b3dd24e61a98 matchede opgave og kortresultat fra V193 samt opgaven fra V192. V193-manifestet blev kontrolleret lokalt, da det ikke lå på den undersøgte sti. Der er ikke skrevet til GitHub.

V192-opgavens felt highest_threshold_reached_pts viste fejlagtigt 19.200. Sidste hele tusind er **19.000**. Rettelsen i V194 ændrer hverken historikken eller pointene. Fra 19.700 giver 50 skønnede aktivitetspoint en saldo på **19.750**. Der mangler 250 til 20.000. V193’s SoMe-pakke og læring er bevaret. Bekræftelsen gentager samme faglige milepæl og udløser ingen ny pakke.
