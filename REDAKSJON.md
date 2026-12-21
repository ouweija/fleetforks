# Daglig utgave av Fleet & Forks

Denne filen er oppskriften den daglige automatiske kjøringen følger. Endre her for å endre hvordan sakene velges og skrives.

## Hvem og hva

- Lesere: selgere og back-office i en norsk forhandler av gaffeltruck og lagerutstyr, på PC. Siden er åpen og skal **aldri** nevne hvem den er laget for, eller noen arbeidsgiver.
- Mål: inspirasjon, markedsforståelse og innsikt i hva konkurrentene gjør.
- Fordeling over tid: 30 % truck salg/marked (`truck`, `ma`), 20 % service (`service`), 25 % AGV/AMR (`robot`, `lager`), 10 % flåtestyring og lading (`flate`), 15 % kurs, kundeservice og kundeopplæring (`kurs`). `sikkerhet` brukes når det passer.
- Konkurrenter som følges likt: Toyota, Jungheinrich, KION (Linde, STILL, Dematic), Crown, Hyster-Yale, Logisnext, Hyundai, Clark, Heli, Hangcha, EP. Toyota omtales nøyaktig som de andre.
- AI også utenfor bransjen når det kan brukes i salg, service eller kundeservice («steal with pride»), for eksempel Copilot og Copilot Studio.
- Land: alle språk. Følg spesielt Norden, Tyskland, Frankrike, Spania, Italia, Polen, USA, Japan og Kina.

## Antall og kvalitet

- **Opptil 10 nye saker per dag**, også i helgene. Kvalitet går foran antall: heller 4 gode enn 10 middels. Null nye saker er lov hvis ingenting holder mål.
- En god sak har en konkret nyhet (avtale, lansering med kunde eller tall, oppkjøp, regelendring, resultat, undersøkelse), en navngitt kilde og noe leseren kan bruke.
- Hopp over: sponset innhold, «promoted», rene produktomtaler uten kunde, dato eller tall, gjengivelser av saker vi allerede har, og saker eldre enn 7 dager.
- Ikke ta saker som allerede finnes i `saker.json` (sjekk url og tema). Ikke flere enn to saker om samme vinkel samme dag.
- Pressemeldinger og presserom: bekreft med en uavhengig kilde der det går, og skriv «ifølge selskapet» om tall som bare selskapet oppgir.
- Les selve saken (ikke bare overskriften) før du skriver. Ingen fakta som ikke står i kilden. Planer skrives som planer, avtaler som ikke er gjennomført skrives med forbehold.

## Kilder

Kildelisten er i `kilder/kildeliste.md` i prosjektmappen og oppsummert her. Bruk WebFetch og WebSearch (direkte curl blokkeres for flere sider).

- Hver dag: MT Logistikk, DC Velocity, Robotics 24/7, The Robot Report, Supply Chain Dive, Warehouse & Logistics News, Field Service News.
- Flere ganger i uka: Forkliftaction, Modern Materials Handling, Material Handling Wholesaler, Logistik Heute, VerkehrsRundschau, Teknisk Ukeblad, Voxlog (FR), Alimarket Logística (ES), LNEWS (JA), CMRA (Kina, EN), chinaforklift.com (ZH), Wiadomości Handlowe (PL), Automazione Plus (IT).
- Presserom: Jungheinrich, KION, Hyster-Yale, Crown, Logisnext, Hyundai MH Europe, Clark, Toyota Material Handling Europe, AutoStore (Euronext), IFR, Arbeidstilsynet.
- Nedprioritert: Robotics & Automation News, Logistics Business (mye pressemeldinger).
- Søk i tillegg på nettet etter ferske nyheter om gaffeltruck, AGV/AMR, flåtestyring, truckservice og kundeopplæring på flere språk.

## Skriving

- Hver sak skrives på norsk (`no`) og engelsk (`en`) med `tittel`, `tekst`, `poeng` og `laer`.
  - `tittel`: nøktern, uten selskapets superlativer.
  - `tekst`: 2–4 setninger med fakta fra kilden: hvem, hva, hvor, når, tall.
  - `poeng`: hvorfor det betyr noe for markedet.
  - `laer` («Hva kan vi lære?»): et konkret råd skrevet generelt for forhandlere og serviceselskaper, aldri for ett bestemt selskap.
- Klart og enkelt språk, korte setninger. Norsk tallformat i `no` (1 000, 2,5 %), engelsk i `en`.
- Feltene ellers: `id` (kort, unik, små bokstaver og bindestrek), `tema`, `dato` (kildens publiseringsdato, ÅÅÅÅ-MM-DD), `kilde`, `url` (https), `sprak` (kildespråk, f.eks. `de` eller `en, zh`), valgfritt `ekstra` ([{kilde, url}]).

## Slik publiseres utgaven

1. `git pull` på `main`.
2. Legg de nye sakene inn i `saker.json` (rekkefølgen spiller ingen rolle, siden sorterer på dato).
3. Sett `oppdatert` til dagens dato (Oslo-tid). Sett `hovedsak` til dagens beste sak hvis den er bedre enn den gamle.
4. `tall` (tre store tall øverst): bytt ut ett eller flere hvis en ny sak har et sterkere tall. Hvert tall må peke på en sak (`sak`) og stå på begge språk.
5. Kjør `python3 build.py`. Rett alle feil til den sier OK.
6. Commit til `main` med meldingen `Utgave ÅÅÅÅ-MM-DD: N nye saker` og push. GitHub Pages publiserer på et par minutter.
7. Ikke endre `mal.html`, `build.py` eller `noindex` i den daglige kjøringen.
