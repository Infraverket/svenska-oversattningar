# Kvalitetschecklista före Pull Request

Gå igenom hela listan innan en översättning skickas in som PR eller publiceras som språkpaket.

---

## 1. Förkontroll (före arbetet)
- [ ] Kontrollerat att ingen öppen eller nyligen mergad svensk PR redan finns i upstream-repot **eller** i en gemensam i18n-hubb (t.ex. `storytold/craft-i18n`).
- [ ] Om en befintlig `sv`-fil redan finns: granskat både git-historik och strängkvalitet (rör inte en färsk mänsklig 99 %-översättning; skriv bara om trasiga eller ofullständiga filer).
- [ ] Läst `CONTRIBUTING.md`, `AGENTS.md`, `README.md`, `.github/PULL_REQUEST_TEMPLATE.md` samt projektets egen översättningsguide (t.ex. `SKILL.md`, `docs/localization.md`, `docs/catalog-format.md`) — kontrollerat målbranch (`dev` vs `main`/`master`), avsaknad av exklusiv plattform (Weblate/Crowdin/Locize/POEditor/Transifex), eventuell `Ready`-gate, AI-policy och eventuella krav på utkastmarkering/attribution.
- [ ] Projektets i18n-format, språk-kod (`sv` vs `sv-SE`) och **alla** registreringsställen (språkväxlare, indexfil, backend-felmeddelanden, startfönster, macOS `Info.plist`, typsnitts-ID:n, e2e-regex) är kartlagda.
- [ ] En kort projektspecifik ordlista (5–20 kärnbegrepp) är framtagen innan översättningen började.

## 2. Kontext & språk (granskningspass)
- [ ] Korta/tvetydiga strängar (1–3 ord, t.ex. *Stock*, *Issue*, *Save*, *Clear*, *Quote*, *Draft*, *Run*, *Match*) har kontrollerats mot källkoden för rätt domän och ordklass (knapp = imperativ, rubrik = substantiv, status = particip), och vid tveksamhet korsrefererade mot projektets norska/danska/tyska/nederländska språkfiler (utan att kopiera tyskt *Sie*/versaler eller nordiska falska vänner).
- [ ] Konsekvent terminologi i hela appen enligt [`ORDLISTA.md`](ORDLISTA.md) + projektets ordlista.
- [ ] Normal svensk versalisering (sentence case) — ingen engelsk Title Case i menyer/knappar.
- [ ] Inga särskrivningar (`användarkonto`, `API-nyckel`, `säkerhetskopiering`).
- [ ] Konsekvent tilltal (*du*) och naturliga felmeddelanden (inte svengelska *"Misslyckades att…"*).
- [ ] Inga produkt- eller varumärkesnamn har översatts, ändrats eller böjts — **inget genitiv-`-s`** på t.ex. programnamn eller tredjepartstjänster (skriv *"API-servern för Open Notebook"*, inte *"Open Notebooks API-server"*).
- [ ] Svensk pluralisering (`one` / `other`) kontrollerad, projektets **faktiska ICU-stöd** verifierat (kopiera aldrig trasig ICU till en `i18next` utan ICU-plugin!), och opluraliserade inline-räknare (`{count} {t('key')}`) använder en oböjlig svensk form (t.ex. `slutfört`, `misslyckades`, `Valda: {{count}}`) så att `1` aldrig ger pluralfel som `1 slutförda`.
- [ ] Körningskomponerade strängar (tomt `%@`, verb före objekt, delade nycklar mellan vyer som `cash`) och tvetydiga förkortningar (t.ex. `H`/`V` → *vågrätt/lodrätt*) är kontrollerade mot källkoden.
- [ ] Inget norskt eller danskt läckage (`æ`/`ø`, *dokumenterer*, *gem*, *slet*, *kladde*, *vedhæft*, *indbakke*, *udbakke*, *nøglering*, *indstilling*).
- [ ] Korta knappar, flikar och tabellrubriker har rimlig längd så de inte spräcker layouten (i TUI-program: kontrollera hårdkodade kolumn-/dialogbredder, byte-längdsberoenden och för konsol-/ISO-program att alla svenska tecken ryms i konsolteckensnittets teckenuppsättning, t.ex. Latin-1/ISO-8859-1).
- [ ] Översatta nyckelordslistor och etikettmatchning i kod (t.ex. bilagepåminnelser inkl. passivformen `bifogas`, och citathuvuden `Från:`/`Ämne:`) är kontrollerade för ordgränser (`\b`) och **Unicode-skiftlägesokänslighet** för `å`/`ä`/`ö` (`FRÅN:`, `ämne:`).
- [ ] Strängar som är identiska med engelska har granskats (endast medvetna undantag som `API`, `OK`, `SSH`, produktnamn).
- [ ] Inga reklaminslag eller ovidkommande texter har lagts in i UI-strängar.

## 3. Teknisk verifiering
- [ ] 100 % nyckelmatchning mot källspråket (inga saknade nycklar, inga extra nycklar, inga ändrade nyckelnamn).
- [ ] Alla platshållare (`{var}`, `{{var}}`, `%s`, `%d`, `:var`, `$t(...)`) finns kvar exakt som i källan.
- [ ] Alla HTML-taggar, Markdown-länkar, escape-tecken (`\n`, `\"`) och ICU-nyckelord (`plural`, `select`, `one`, `other`) är intakta.
- [ ] `python3 scripts/validate_i18n.py --brand "<Produktnamn>"` (eller formatets motsvarande verktyg som `msgfmt --check`) har körts med 0 fel.
- [ ] Filformat (UTF-8 utan BOM, radslut, indentering, avslutande radbrytning, sortering) matchar projektets övriga språkfiler.
- [ ] Svenska är korrekt registrerat i projektets språklista/språkväxlare, backend-felmeddelanden och OS-/startfönsterfiler — utan att lägga till `sv` i projektets "verified/auto-default"-lista om denna kräver mänsklig helgranskning i körande app. Kontrollera även om befintliga enhetstester eller webbläsartester använder `sv`/`sv-SE` som *"unsupported locale"*-fixture och uppdatera dessa till ett faktiskt ostött språk.
- [ ] Projektets `.github/workflows/*.yml` har kontrollerats och dess egna linter/formaterare/i18n-extraktor/tester/build har körts isolerat i Docker (`:ro` + `/tmp/work`) och passerat (inkl. idempotenta diff-kontroller som `locale:extract` och verifiering av att tekniska CSS-/formelvärden i språkfiler inte har översatts), och alla lokala arbetskataloger är verifierat `CLEAN`.

## 4. PR & spårbarhet
- [ ] Commits är DCO-signerade (`git commit -s`), riktade mot rätt målbranch (`main`/`master`/`dev`), och branchen innehåller **endast** ändringar för den svenska översättningen.
- [ ] PR-beskrivningen följer projektets PR-mall + [`PR-MALL.md`](PR-MALL.md) med öppen AI-redovisning, nyckeltal, exakt vilka verifieringssteg som körts (och vad som inte körts) samt länk till `https://infraverket.eu/oversattningar/`.
- [ ] Eventuella CLA-kontroller och automatiska granskningsbotar har kontrollerats direkt efter PR-öppning (verifiera varje bot-fynd mot källkoden före ändring).
- [ ] Programvaruposten i Infraverkets EmDash och i [`README.md`](README.md) är uppdaterad (`sv_translation_enabled`, status, datum, PR-URL och GitHub-URL).
