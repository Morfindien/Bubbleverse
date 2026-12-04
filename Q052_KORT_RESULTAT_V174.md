# Q052 V174 · V173 verificeret og 41 intervaller klar til sammenligning

**FORTSÆT · Matematikmotor 2.4.0 til V175.** V173 er optaget én gang. Teknisk status er PASS_CONDITIONAL_SCOPED. Q052 er fortsat åben.

| Område | Samlet signeret fejl i ideel parret optisk dybde |
|---|---:|
| Første celle, række 4860 | [−7,598 × 10⁻⁹, −7,345 × 10⁻⁹] |
| Anden celle, række 4859 | [+2,070 × 10⁻⁹, +3,076 × 10⁻⁹] |
| Sum efter to celler | [−5,527 × 10⁻⁹, −4,270 × 10⁻⁹] |
| Sum efter 42 celler | [−1,743 × 10⁻⁷, +5,960 × 10⁻⁷] |

Grænserne er afrundet udad. Første celle giver den nedre grænse 7,345 × 10⁻⁹ for den største absolutte fejl på nettet. De øvrige 40 enkeltceller og alle summer fra og med tredje celle indeholder nul. Fortegnet efter 42 er derfor åbent. Grænserne gælder de arkiverede kubiske kurvers ideelle integraler mod den kildebaserede reference under præmisserne om fast B★ og matchede starttilstande. V173-certifikatet blev genskabt byte for byte. En særskilt kontrol efterprøvede fortegn, afrunding, maksimumsgrænser og 42 summer fra startpunktet.

## Hvad arkivet kan bære

Begge V149-armes history.csv har 4.861 rækker og eksport af den diagnostiske wrappers kumulative Thomson-dybde med start ved z=0. Vi matchede 42 knuder pr. arm, række 4819 til 4860, mod V168/V173 på rødforskydning, konform tid, opacitet og opacitetskurvatur med de eksakte binary64-værdier. Det giver 41 hele intervaller fra z≈809,6825 ned til z≈789,285. De to historikfiler, de to startkvitteringer og de to kapsler for den øverste celle matcher løbsmanifestets SHA-256. De tre arkivdele matcher deres artifact-digests og det samlede arkiv.

Ved z=810 giver startkvitteringen den termiske tilstand og kapslen den returnerede tidskoordinat. Den diagnostiske eksport stopper ved række 4860. Den beskårne celle fra z=810 til række 4860 har derfor kun den verificerede ideelle sammenligning. Feltet tau_reio_output beskriver reionisationsdybden og har sin egen betydning. V175 får de seks oprindelige datafiler og deres kildehenvisninger i Q052_HISTORIKGRUNDLAG_V174.zip.

## Én næste opgave

V175 skal sammenligne ændringer i de eksporterede kumulative værdier med de ideelle tilvækster på de 41 hele intervaller. Summér fra den højeste gemte knude og kontrollér præfikserne ved direkte at trække de gemte endepunktsværdier fra hinanden. Det viser, hvor meget eksportens afrunding betyder for det hidtidige fejlregnskab. Ingen ny native simulering eller observation indgår i V174. De realiserede Q052-suprema og den fulde Q051-sammenligning står åbne.

## Oprindeligt spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

## Journal, leverance og point

Journalen bevarer hele V173 og tilføjer indtaget og den valgte V175-opgave. Nøgle `Q052-V174-INGEST-aec0c13d26b24f3a081db50092f5e00f01ba2a7be4c91b5f11f3c1260f8f890b`. Heuristisk arbejdsskøn 52 point, samlet 18.666 og 334 til næste tærskel. V173’s eksisterende SoMe-pakke og læringsforklaring er bevaret. V174 udløste ingen ny pakke. Ekstern publicering er ubekræftet.

Fire V173-filer matcher projektets hovedgren. Den eksakte V173-reproduktionspakke blev hashverificeret fra arkivkopien, da GitHub-opslaget ved roden ikke returnerede filen. V174-filerne er klargjort til manuel tilføjelse som nye versionsfiler ved projektets rod. [Kontrolleret GitHub-version](https://github.com/Morfindien/Bubbleverse/tree/7107d333bc73da4a19774db61ca2f6d9a22603af)
