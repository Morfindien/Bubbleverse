# BUBBLEVERSE — OVERLEVERING

**Q052 V165 · FORTSÆT · næste motor er Resultatindtag og routing 2.4.0 → V166.**

## Oprindeligt spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

## Resultat

På det nye lukkede interval 789–790 er den signerede H-fejl fra −0,0008022927201859 til +0,0001371391197291 Mpc⁻¹, med bredde højst 0,0009394318399149 Mpc⁻¹. Den relative fejl er fra −255,504930 til +43,586322 ppm med bredde højst 299,091251 ppm. For 789–810 er den signerede relative fejl fra −255,504930 til +63,463360 ppm og bredden højst 318,968289 ppm. Alle viste ender er afrundet udad. Fortegnet er opslag minus positiv fysisk reference ved samme z. Referencen står i nævneren.

| Rødforskydning | Øvre grænse for absolut relativ fejl |
|---|---:|
| 789–810 | 256 ppm |
| 790–810 | 239 ppm |
| 798–810 | 83 ppm |
| 799–810 | 65 ppm |

## Udførte beregninger og rækkevidde

Tre kubikstykker, begge sider af knuderne 31719 og 31720, positiv Friedmann-gren og positiv kildebetingelse ned til 789. Der er 1.024 lukkede delintervaller. Hver af de fine bokse for begge fejlmål ligger i sin grovere boks fra kontrollen med 256 delintervaller. Den nye punktboks ved 790 ligger i begge tilstødende delcellers bokse og overlapper V163-punktboksen. Tolv arkivposter (seks per arm, fire forskellige z i alt) matchede bit for bit. De fire oprindelige råfiler matchede deres SHA-256, og indholdet gav præcis V164-udtrækket. En frisk udpakning og genkørsel genskabte certifikatet byte for byte. SHA-256 er `8b29afa8dddec2107baa6113f9e64695e88a3b0392d0d98613386c75752ea17a`.

Dette er en beregnet grænse under det fastlåste B★, V105-startgrundlag, korrekt afrundet log og den arkiverede binary64-operationsfølge. Begge numeriske evalueringsveje deler de fysiske input. Den bredere omslutning udgør ingen måling af en større faktisk fejl. Ingen ny native integration eller astronomisk observation indgår. Q051’s grænser for elektronfraktion og Thomson-optisk dybde kan først prøves fuldt ud, når de realiserede forløb og deres numeriske fejl er valideret. Konform tid står særskilt åben.

## Reproduktion og næste handling

Udpak Q052_REPRODUKTION_V165.zip og kør `python verify_delivery.py --coarse`. Metodebevis, kode, fastlåste input og SHA-256-manifest er med. Resultatindtag skal kontrollere det nye certifikat, samlingen ved 790 og V164-journalens præfiks, optage resultatet én gang og identificere den næste konklusionskritiske afhængighed. Ved uoverensstemmelse registreres den første reproducerbare afvigelse. Stop efter én begrundet routing i Q052.

## Status og regnskab

WORKFLOW_STATE READY_FOR_HANDOFF · SCIENTIFIC_STATE INCONCLUSIVE · TECHNICAL_STATE PASS (den afgrænsede opgave). Runden gav 54 heuristiske aktivitetspoint (12 analyse, 17 beregning, 4 kildearbejde, 21 validering), i alt 18.174. Ny faglig milepæl Q052-SCI-V165-H789-BOUND. SoMe-pakke Q052-V165-H789-PUBLIC-R1 er klargjort, og hele teksten er integreret i journalen. Ekstern udgivelse er ikke foretaget. Nye versionsfiler er klar til manuel upload til roden af Morfindien/Bubbleverse.

## Setup og kilder

Python 3.12.16, mpmath 1.3.0, 240-bit dyadiske intervaller og alternativ 95-cifret intervalberegning. Anbefalet næste setup er lokal Python-genkørsel med hashkontrol og projektadgang (C/A). Modellens reasoning-niveau er ubekræftet. Ved fejlet reproduktion fastholdes eksakte input og første afvigelse. De fire GitHub-blobs for V164-opgave, journal og evidens samt V163-certifikatet matcher lokale filer. Kildecommit for simulationen er 5a131c91d657dd9a7c6364cc45b038710f8d0d97. Arkiv-run 45109440243. Det strukturerede handoff indeholder øvrige referencer og checksums.
