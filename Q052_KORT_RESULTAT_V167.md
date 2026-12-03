# BUBBLEVERSE — OVERLEVERING

**Q052 V167 · FORTSÆT · næste motor er Resultatindtag og routing 2.4.0 → V168.**

## Det oprindelige spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

## Hvad certifikatet viser

| Størrelse i den fastlåste simulation | Antal | Øvre grænse for den absolutte fejl |
|---|---:|---:|
| Tilvækst i konform tid fra z = 810 til en gemt knude | 42 | 0,000678199922 Mpc |
| Konform tidsafstand mellem to naboknuder, inklusive øverste knude til 810 | 42 | 0,000039723276 Mpc |

Tidskoordinaten bruger CLASS-enheder med c = 1. De 42 gemte rødforskydninger ligger fra cirka 789,285 til 809,6825. En fast forskydning af hele tidsaksen falder bort ved subtraktion. Begge største øvre ender forekommer ved række 4819. Her er den signerede akkumulerede fejl fra −0,00032510720453 til +0,00067819992173 Mpc. Alle 84 signerede omslutninger indeholder nul. Fortegnet og en positiv mindste afvigelse er derfor uafgjorte. En øvre intervalende er ikke en realiseret fejl.

## Beregning og kontrol

Den native tilvækst er differensen af to arkiverede binary64-tal fortolket eksakt. Referencen er integralet af 1/H_B★ fra den lavere til den højere z. Vi brugte dels 1/H_B★=(1+δ)/H_native med den signerede opslagsfejl δ og afrundingsbudget for kubikken, dels en direkte intervalberegning fra Friedmann-summen og de validerede energiankre ved 800 og 810. Begge metoder bruger samme fastlåste fysiske reference. Hvert trin blev kontrolleret for positiv nævner og overlap. De signerede nabofejl blev beregnet ved integration over det enkelte interval.

To inddelinger med 16 og 64 delstykker per grundinterval gav forenelige kontrolbokse. Største akkumulerede intervalbredde faldt fra under 0,001286141 til under 0,001003308 Mpc. For nabofejlen var de tilsvarende bredder under 0,000054971 og 0,000047543 Mpc. De udadrettede ender og bredder for hver knude kan genfindes i Q052_TIDSCERTIFIKAT_V167.json. Fuld udledning ligger i PROOF_V167.md i reproduktionspakken.

De seks underliggende arkivfiler og deres runner-manifest blev hashkontrolleret. De gav samme knuder, anker og H-rækker som V166. En frisk udpakning og genkørsel genskabte certifikatet byte for byte. En separat rational kontrol afstemte alle 84 intervaller mod begge veje og inddelinger og genberegnede begge maksimumsgrænser. Ingen ny native integration eller observationsmåling indgår.

## Videnskabelig status

**READY_FOR_HANDOFF · INCONCLUSIVE for Q052 · PASS for tidsopgaven.** Resultatet begrænser fejlen i tidsafstandene i det optiske integral for denne del af nettet. Den absolutte tidsforskydning ved 810, tiden mellem knuderne, opacitetens værdier, de fulde elektronforløb og den akkumulerede Thomson-forskel kræver andre kontroller. Q051’s kriterier for de realiserede suprema står åbne.

## Næste handling og reproduktion

**Resultatindtag og routing 2.4.0 → V168.** Genkør Q052_REPRODUKTION_V167.zip, kontrollér de to maksimumsgrænser og journalens V166-præfiks. Optag resultatet én gang, og afklar ud fra arkivets opacitetskoefficienter, hvilken del af Thomson-fejlen der kan afgrænses ved de 42 tidsafstande. Stop efter indtagsbeslutningen og én begrundet routing, eller dokumentér den første reproducerbare afvigelse.

Brug Python 3.12.16, mpmath 1.3.0 og aktive assertions. Udpak Q052_REPRODUKTION_V167.zip og kør `python verify_delivery.py`. SHA-256 for certifikatet er `038d1d544ff883ab0a99feb14a8494902a56e7afd00ce4b722e457e55260b234`. Lokal intervalregning med hashkontrol er det anbefalede næste setup. Ved en modstrid afprøves den første afvigende knude med højere præcision. Modellens reasoning-niveau er ubekræftet.

## Journal, point og kilder

70 heuristiske aktivitetspoint (18 analyse, 24 beregning, 4 kildearbejde, 24 validering), i alt 18.286. Næste tærskel er 19.000. Den faglige milepæl Q052-SCI-V167-ETA42 udløser pakken Q052-V167-ETA42-PUBLIC-R1. Journalen indeholder hele pakken og læringsforklaringen. Ekstern publicering er ikke foretaget. De versionsbestemte V167-filer er klar til manuel upload til projektets rod.

Kørt 2026-12-03T21:07:10+00:00. V166-evidens, opgave og journal matcher tre GitHub-blobs ved commit 5ef7c41a6f4295700d67036bc6108e81c128ac70. [Fastlåst projektversion](https://github.com/Morfindien/Bubbleverse/tree/5ef7c41a6f4295700d67036bc6108e81c128ac70) · [Oprindelige rådata, forsøg 1](https://github.com/Morfindien/Bubbleverse/actions/runs/45109440243)
