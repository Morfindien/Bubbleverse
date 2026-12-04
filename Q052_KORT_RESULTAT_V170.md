# Q052 V170 · Verificeret tidsbidrag til Thomson-dybden

**FORTSÆT · Q052 er åben.** V169 er optaget én gang. Certifikatet blev genskabt byte for byte. **Teknisk status: PASS_CONDITIONAL_SCOPED. Videnskabelig status: INCONCLUSIVE.** Valgt næste motor: **Matematikmotor 2.4.0 → V171**. Overdragelsen er klargjort.

CASE ID: `LOCAL-Q052-NATIVE-REALIZATION-CERTIFICATION-V1` · TARGET_Q: `Q052` · kørt 2026-12-04T05:34:23+01:00 (Europe/Copenhagen).

## Det eksakte spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

## Hvad certifikatet viser

På 42 intervaller fra z = 810 til z ≈ 789,285, med begge arkiverede opacitetsprofiler fastholdt, ligger fælles tidsafstands bidrag til optisk dybdeforskel L−R i tabellens interval. Tallene er dimensionsløse og afrundet udad.

| Bidrag | Signeret interval for hele blokken | Største absolutte celleloft | Største absolutte præfiksloft |
|---|---:|---:|---:|
| L | [−0,0000002914576141247467; +0,0000005808811369307606] | 0,0000000311503048350809 | 0,0000005808811369307606 |
| R | [−0,0000002913857342787574; +0,0000005807373568250606] | 0,0000000311425108717770 | 0,0000005807373568250606 |
| L−R | [−0,0000000000718798459894; +0,0000000001437801057000] | 0,0000000000077939633040 | 0,0000000001437801057000 |

Alle seks maksimumsgrænser forekommer ved række 4819. Alle signerede celle- og præfiksintervaller indeholder nul. Fortegnet på den faktiske fejl er uafgjort. De seks tal er øvre grænser, og præfikserne ender ved de arkiverede knuder.

**Direkte output:** To PASS-linjer fra `verify_delivery.py`, 42 celle- og præfiksbokse for hver kanal og byteidentisk V169-certifikat (`c32dcbc431b25d5714ee18a44eae1aba2ea4c35e4bbb1973138f5998aad06c78`). Den første kubik beskæres ved η(810). Alle 84 middelrater og 82 uafkortede stykker er kontrolleret. Ingen ny native simulering eller observation.

**Teknisk betydning:** Den samme signerede afstandsfejl d ganger forskellen i de to faste middelrater: d × (A_L − A_R). Raterne og den fælles usikkerhed skal kobles, før produkterne afgrænses.

**Fysisk betydning:** Resultatet afgrænser ét bidrag i det fastlåste forsøgs fejlregnskab. Selve opacitetsprofilernes fejl, hele z-domænet, de realiserede elektron- og Thomson-maksima og deres Q051-sammenligning er endnu uafgjort. Der er hverken ny falsifikation eller en ny fysisk anomali. Tidligere anomalier og rettelser forbliver i journalen.

## Ét næste trin

Send `LOCAL-Q052-V171-PAIRED-OPACITY-PROFILE42` til Matematikmotor 2.4.0. På samme 42 celler skal motoren afgrænse den **parrede profilfejl**. Den kan beregnes som forskellen mellem (1) den arkiverede parrede middelrate ganget med den kilde-reelle tidslængde og (2) den kilde-reelle parrede optiske integralværdi over samme fysiske z-endepunkter. Gennemgå først, om den allerede validerede kilde-reelle elektronforskel kan bruges på den beskårne ankercelle, og kontrollér fortegnskonventionen i råkvitteringerne. En tidligere kildeberegning må kun genbruges på sit beviste domæne.

**Accept:** Signerede udadrettede celle- og præfiksgrænser på det validerede domæne. **Stop:** Når alle 42 celler er certificeret eller den første præcise, manglende forudsætning er dokumenteret med et bevaret verificeret præfiks. Ingen ny native kørsel, ingen bred litteratursøgning og ingen gentagelse af V169 som nyt arbejde. En afklaring kan ændre det samlede fejlregnskab; V170 giver endnu ikke grundlag for Motor 14.

## Point og SoMe

```text
RUN COST: 39 pts
TOTAL WORK POINTS: 18433 pts
SOME INTERVAL: 1000 pts
NEWLY CROSSED SOME MILESTONES: []
NEXT SOME MILESTONE: 19000 pts
POINTS TO NEXT SOME MILESTONE: 567 pts
SOME PACKAGE STATUS: NOT_DUE
SCIENTIFIC STATUS: ACTIVE / INCONCLUSIVE
NEXT SCIENTIFIC ENGINE: BUBBLEVERSE.MATHEMATICS 2.4.0
```

Skøn: 12 analyse, 3 beregning, 9 kildearbejde og 15 validering. V169’s 68 point er allerede med i de 18.394 fra V169. Genkørslen skaber ingen ny videnskabelig milepæl. V169’s SoMe-pakke og den samme læringsforklaring er bevaret i den fulde journal. Ekstern publicering er ubekræftet.

## Journal, proveniens og GitHub

- Replay: Udpak den **eksakte** `Q052_REPRODUKTION_V169.zip`, og kør `env -u PYTHONOPTIMIZE python3 -I verify_delivery.py`. Pakke-SHA-256: `d06a264dab24b8735ad9f66686973d73a2bbc5c07e501b7cb2472d2693213412`.
- Indtagsnøgle: `Q052-V170-INGEST-c32dcbc431b25d5714ee18a44eae1aba2ea4c35e4bbb1973138f5998aad06c78`. De ubearbejdede kildereferencer for beregningen og claim-koblinger er i [Q052_EVIDENS_V170.json](Q052_EVIDENS_V170.json).
- V169-journal, handoff, certifikat og kort resultat matcher [projektets kontrollerede hovedgren](https://github.com/Morfindien/Bubbleverse/tree/c6c7f5b408f457908d226c9f64b28a18b40b84bc) ved det angivne commit. ZIP-filen blev gendannet og hash-verificeret separat; GitHub returnerede ikke den fil ved roden af dette commit.
- Til GitHub: Tilføj de fem V170-filer som nye versionsfiler i roden. Bevar V169-filerne. Arkivér den eksakte V169-reproduktionspakke, hvis den endnu ikke har en stabil GitHub-placering, og tilføj kun referencer i verificerede eksisterende indeks. Se [Q052_OUTPUT_MANIFEST_V170.json](Q052_OUTPUT_MANIFEST_V170.json) for filroller og hashes. **V170 er klargjort til manuel upload; ingen GitHub-opdatering er foretaget.**

[Samlet journal](Q052_INGESTION_OG_SAMLET_JOURNAL_V170.md) · [Næste motoropgave](Q052_MATEMATIKOPGAVE_V170.json)
