# Q052 V160 · V159 er genkørt og registreret

**FORTSÆT · ACTIVE · INCONCLUSIVE.** Resultatindtag 2.4.0 accepterer V159 inden for certifikatets forudsætninger dækker. På den nye blok 799–800 er den øvre absolutte relative H-fejl 64 ppm. Samlet dækker V155, V157 og V159 hele intervallet 799–810 med højst 65 ppm. De signerede ydre grænser for hele intervallet er −64,5999964515 til +63,4633591546 ppm, afrundet udad.

## Oprindeligt spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

## Udførte kontroller

- Handoffets fingeraftryk, fem refererede filer og alle 16 manifestposter i reproduktionspakken stemte. En frisk genkørsel producerede V159-certifikatet byte for byte. Kildecommit og afrundingskonvention matcher de foregående blokke.
- 3.328 lukkede delintervaller dækker 799–810 uden huller. Ved z=800 ligger V159's absolutte og relative punktindeslutninger i begge nabobokse, og de overlapper V157's punktindeslutninger. Den tidligere samling mellem V157 og V155 ved z≈809,8167709474 blev også kontrolleret. Den samlede signerede grænse er uændret fra V158. Det nye er selve dækningen ned til 799.
- Begge baggrundstabeller og begge kaldspor blev verificeret mod V158's råfilhashes. De otte poster på 799–800 gav samme udtræk som V158. Kontrollen genbruger V159's verificeringskode og data. Der blev ikke kørt ny native tidsintegration.
- Indtaget er registreret én gang med nøglen `Q052-V160-INGEST-7ace84472f0ce116f7709babd89bf1e617afd8ae3ee0ffab69f38c6925e13a22`. V159's resultater, kildepræmisser, tidligere journal og leverede formidling er bevaret. Genkørslen tilføjer ingen uafhængig observation.

## Næste motor og opgave

**Matematikmotor 2.4.0 → V161.** Den første sammenhængende strækning uden en fejlgrænse for H ligger umiddelbart under z=799. Arkivet indeholder tre kubiske splinestykker på 798–799 mellem kernerækker 31704–31707 med nabokontrolrækker 31703 og 31708. Hver arm har fire RHS-kald og to outputposter ved tre forskellige z. Det omfatter native kald, hvor baggrundsopslaget bruges i beregningen. Arkivet fastlægger tabelsiden af næste test.

Brug samme B★ og energiforankring som i V159. Kontrollér fortsættelsesbetingelserne over 798–799 og certificér én udadrettet blokgrænse for H_native − H_B★, absolut i Mpc⁻¹ og relativt med H_B★ som nævner. Kontrollér knuder, arkivposter og samlingen ved z=799. Den dokumenterede afgrænsning af H er en forudsætning for at kontrollere fejlforplantning i det valgte forløb. Konform tid, elektronbaner og Thomson-dybde kræver særskilte certifikater. Den faktiske maksimale forskel i de to observabler er uafgjort.

## Aktivitet, reproduktion og arkivering

47 heuristiske aktivitetspoint (12 analyse, 9 beregning, 8 kildeafstemning, 18 validering). Samlet **17.858**, med **142** til 18.000. V160 registrerer det allerede formidlede V159-resultat og finder næste testgrundlag. Der udløses ingen ny pakke.

Kør under Python 3.12.16 og mpmath 1.3.0 med assertions aktiveret.

```text
python q052_audit_v160.py INPUT_V159 PAKKER_V159 Q052_SEGMENTCERTIFIKAT_V155.json RAW_V152 AUDIT_V160.json
```

INPUT_V159 indeholder V159-handoff, journal, rapport og blokcertifikat. PAKKER_V159 indeholder de oprindelige V159-reproduktions- og SoMe-arkiver. RAW_V152 indeholder `measured/L` og `measured/R` fra den fastlåste måling. Resultatets auditobjekt ligger i Q052_EVIDENS_V160.json under `coverage_audit`.

De fire V159-Git-blobs (rapport, journal, håndoff og certifikat) samt V155-certifikatet blev afstemt på GitHub. Reproduktions-ZIP'en stammer fra den oprindelige filleverance. V160-filerne er klargjort under nye navne i projektets rod. V160 er endnu ikke arkiveret på GitHub. [GitHub-base](https://github.com/Morfindien/Bubbleverse/tree/51a63e2e357b978aaaeced68db8089240b393335) · [Målearkiv](https://github.com/Morfindien/Bubbleverse/actions/runs/45109440243)

Kørt 2026-12-03T02:24:41+01:00 (Europe/Copenhagen).
