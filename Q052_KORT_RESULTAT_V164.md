# Q052 V164 · BUBBLEVERSE — OVERLEVERING

**FORTSÆT · ACTIVE / INCONCLUSIVE.** V163 blev genkørt og optaget én gang i den samlede V164-journal. Næste motor er **Matematikmotor 2.4.0 → V165**.

## Oprindeligt spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

## Hvad der er kontrolleret

| Domæne | Absolut relativ H-opslagsfejl |
|---|---:|
| 790–810 | ≤239 ppm |
| 798–810 | ≤83 ppm |
| 799–810 | ≤65 ppm |

Det signerede interval på 790–810 er [−238,236720, +63,463360] ppm, afrundet udad. Grænserne gælder én fast simulation. Den korte V163-rapports historiske sætning om 83 ppm er korrigeret i journalen med V162 og det eksakte samlede certifikat som grundlag.

- En frisk genkørsel genskabte V163-certifikatet byte for byte. Handoff, alle seks V163-leverancer, 19 ZIP-manifestposter og samlingen ved z = 798 stemte.
- Fra GitHubs råarkiv matchede tre dele, kvitteringen, begge baggrundstabeller og begge kaldspor deres registrerede hashes. Det genudtrukne V163-inventar matchede. På 789–790 gav seks arkivposter fra hver arm bitidentiske H-opslag. Der blev ikke kørt ny native tidsintegration.
- Maksimalfejl i elektronfraktion og Thomson-optisk dybde står åbne. Certifikatet afgør H-opslaget inden for sit domæne under de angivne forudsætninger.

## Én næste opgave

**Matematikmotor 2.4.0 → V165 · `LOCAL-Q052-V165-H789-NATIVE-REFERENCE-BLOCK`.** Certificér den signerede H-opslagsfejl på 789–790. Tre kubikker mellem rækkerne 31718–31721, naborækker 31717 og 31722, 12 rå vidner. Afstem ved z = 790. Aflever én blokgrænse eller dokumentér den første reproducerbare hindring.

## Reproduktion og overlevering

Kør `python q052_audit_v164.py INPUT_V163 RAW CASEJOURNAL_V163 AUDIT_V164.json` med Python 3.12.16, mpmath 1.3.0 og aktive assertions. `INPUT_V163` indeholder den originale V163-opgave, dens seks hashbundne filer og den modtagende motor gemt under navnet i opgaven. Motorens vedhæftede kopi (6) matcher bytes for den refererede kopi (5). `RAW` indeholder mappen `measured/` fra de tre hashverificerede rå arkivdele i numerisk rækkefølge. Sammenlign det dannede objekt med `coverage_audit` i V164-evidensen. Brug den vedhæftede W49-R2-casejournal som `CASEJOURNAL_V163`.

Q052 fik 43 heuristiske aktivitetspoint (10 analyse, 9 beregning, 10 kildearbejde, 14 validering). **I alt 18.120**, 880 til næste milepæl. Eksisterende V163-SoMe-pakke bevaret, ingen ny udløsning.

De nye V164-filer er klargjort til projektets rod. V163’s fire GitHub-blobs matcher de anvendte lokale filer. V164 er klar til manuel upload. Handoffet er forberedt til matematikmotoren.

Kørt 2026-12-03T15:34:43+00:00 · 2026-12-03T16:34:43+01:00 (Europe/Copenhagen). [GitHub-råarkiv](https://github.com/Morfindien/Bubbleverse/actions/runs/45109440243)
