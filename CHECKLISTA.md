# Kvalitetschecklista före Pull Request

Gå igenom hela listan innan en översättning skickas in som PR eller publiceras som språkpaket.

---

## 1. Förkontroll (före arbetet)
- [ ] Kontrollerat att repot **inte är arkiverat (`isArchived: false`)**, verifierat rätt värdplattform (att GitHub inte bara är en spegel för t.ex. **GitLab** eller Codeberg) samt att ingen öppen eller nyligen mergad svensk PR/MR redan finns i upstream-repot **eller** i en gemensam i18n-hubb (t.ex. `storytold/craft-i18n`).
- [ ] Kontrollerat verklig källfil (`en-US` vs `en-GB`) och kört `git log -n 5` på befintlig `sv`-fil (fångar dolda synkar från t.ex. Translatewiki/Transifex utan rotfil, samt avslöjar fel språk som nordsamiska `se` i mappen `sv/` eller äldre avvikande engelska); rör inte en färsk mänsklig 99 %-översättning.
- [ ] Läst `CONTRIBUTING.md`, `CONTRIBUTE.md`, `AGENTS.md`, `README.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/semantic.yml`, `.github/workflows/*.yml` (inkl. `pr-metadata` / `pr-policy`-kontroller för titel, rubriker, länkat issue och förbud mot AI-trailers i commits), projektets webbplats (för extern AI-policy som `no-ai-please`) samt lokal översättningsguide (`SKILL.md`, `docs/localization.md`, `docs/internationalization.md`) — kontrollerat målbranch (`dev`/`develop`/`edge` vs `main`/`master`), om externa PR:er är pausade/stängda, avsaknad av exklusiv plattform (Weblate/Crowdin/Translatewiki/Locize/POEditor/Transifex), juridisk/regulatorisk risk (t.ex. e-signatur/eIDAS i omergad fork), eventuell `Ready`/`ready-for-dev`-gate, ECA/CLA, AI-policy och krav på attribution.
- [ ] Projektets i18n-format, språk-kod (`sv` vs `sv-SE`) och **alla** registreringsställen (språkväxlare, indexfil, backend-felmeddelanden, startfönster, macOS `Info.plist`, typsnitts-ID:n, e2e-regex) är kartlagda.
- [ ] En kort projektspecifik ordlista (5–20 kärnbegrepp) är framtagen innan översättningen började.

## 2. Kontext & språk (granskningspass)
- [ ] Korta/tvetydiga strängar (1–3 ord, t.ex. *Stock*, *Issue*, *Due*, *Save*, *Clear*, *Quote*, *Draft*, *Run*, *Match*) och räknarkolumner (`Failed Login`, `Associated`, `Ungraded`) har kontrollerats mot källkoden för rätt domän, ordklass och numerus, och vid tveksamhet korsrefererade mot norska/danska/tyska/nederländska språkfiler samt projektets skapares eget modersmål (t.ex. `fr_FR`).
- [ ] Funktionella bieffekter i strängar är kontrollerade i källkoden: om naturliga datumfält bara tolkar engelska (exempel på engelska), om slash-kommandon registreras översatta eller på engelska, om `{time}` kan innehålla både datum och klockslag (inget `"kl. {time}"`), och om skenbara platshållare byts mot hårdkodade engelska ord.
- [ ] Konsekvent terminologi i hela appen enligt [`ORDLISTA.md`](ORDLISTA.md) + projektets ordlista.
- [ ] Normal svensk versalisering (sentence case) — ingen engelsk Title Case i menyer/knappar.
- [ ] Inga särskrivningar (`användarkonto`, `API-nyckel`, `säkerhetskopiering`), inga trippelkonsonanter (`Måtttyp` → `Mätvärdestyp`, `fjärr-register`), inget `-s` direkt efter platshållare (`{{brandName}}s`, `{{entity}}s`), inga översatta tangentnamn/YAML-frontmatter-nycklar (`title:`) och inga namnkollisioner i kontoplaner/kategoriträd.
- [ ] Konsekvent tilltal (*du*) och naturliga felmeddelanden (inte svengelska *"Misslyckades att…"*); rensat gamla `[Auto-translated]`-markörer först när varje markerad sträng har granskats.
- [ ] Inga produkt- eller varumärkesnamn har översatts, ändrats eller böjts — **inget genitiv-`-s`** på t.ex. programnamn eller tredjepartstjänster (skriv *"API-servern för Open Notebook"*, inte *"Open Notebooks API-server"*).
- [ ] Svensk pluralisering (`one` / `other`, explicit `n != 1` i Go/PHP så att `0` inte får fransk `n > 1`-singular) kontrollerad, projektets **faktiska ICU-stöd** verifierat (kopiera aldrig trasig ICU till en `i18next` utan ICU-plugin!), och opluraliserade inline-räknare (`{count} {t('key')}`) använder en oböjlig svensk form (t.ex. `slutfört`, `misslyckades`, `Valda: {{count}}`) så att `1` aldrig ger pluralfel som `1 slutförda`.
- [ ] Körningskomponerade strängar (tomt `%@`, verb före objekt, UI-påhäng som `"..."` efter `Laddar` eller `New {type}` med färdigt `"Ny mapp"`, PHP `date()`-escaping `\j\a\n\u\a\r\i`, Go `fmt.Sprintf` `90%%`, delade nycklar mellan vyer som `cash`) och tvetydiga förkortningar (t.ex. `H`/`V` → *vågrätt/lodrätt*) är kontrollerade mot källkoden.
- [ ] Befintliga `sv`-filer har helgranskats även efter glömda språknamn (`"Swedish"`), läckta LLM-prompter, föråldrade/inverterade hjälptexter och separata overlay-/ramverksfiler (`i18n_native_overlay.rs`, `*_lang.php`).
- [ ] Inget norskt eller danskt läckage (`æ`/`ø`, *dokumenterer*, *gem*, *slet*, *kladde*, *vedhæft*, *indbakke*, *udbakke*, *nøglering*, *indstilling*).
- [ ] Korta knappar, flikar och tabellrubriker har rimlig längd så de inte spräcker layouten (i TUI-program: kontrollera hårdkodade kolumn-/dialogbredder, byte-längdsberoenden och för konsol-/ISO-program att alla svenska tecken ryms i konsolteckensnittets teckenuppsättning, t.ex. Latin-1/ISO-8859-1).
- [ ] Översatta nyckelordslistor och etikettmatchning i kod (t.ex. bilagepåminnelser inkl. passivformen `bifogas`, och citathuvuden `Från:`/`Ämne:`) är kontrollerade för ordgränser (`\b`) och **Unicode-skiftlägesokänslighet** för `å`/`ä`/`ö` (`FRÅN:`, `ämne:`).
- [ ] Strängar som är identiska med engelska har granskats (endast medvetna undantag som `API`, `OK`, `SSH`, produktnamn).
- [ ] Inga reklaminslag eller ovidkommande texter har lagts in i UI-strängar.

## 3. Teknisk verifiering
- [ ] 100 % nyckelmatchning mot källspråket (inga saknade nycklar, inga extra nycklar, inga ändrade nyckelnamn).
- [ ] Alla platshållare (`{0}`, `{var}`, `{{var}}`, `%s`, `%d`, `%COUNT%`, `[[[VAR]]]`, `:var`, `$t(...)`) och avsiktliga inledande/avslutande mellanslag i inline-fragment finns kvar exakt som i källan.
- [ ] Alla HTML-taggar (inga trasiga mellanslag som `< br / >`), Markdown-länkar, escape-tecken (`\n`, `\"`, `\\\\`) och ICU-nyckelord (`plural`, `select`, `one`, `other`) är intakta.
- [ ] `python3 scripts/validate_i18n.py --brand "<Produktnamn>"` (eller formatets motsvarande verktyg som `msgfmt --check`) har körts med 0 fel.
- [ ] Filformat (UTF-8 utan BOM, radslut, indentering, avslutande radbrytning, sortering, YAML-typparitet & citerade `'YES'`/`'NO'`, CSV-citat utan ASCII-`"` i bräckliga parsrar samt Lingui-formatets flerradiga `msgstr "rad 1\n"`) matchar projektets övriga språkfiler; i multispråksfiler är 0 icke-`sv`-fält ändrade.
- [ ] Svenska är korrekt registrerat i projektets språklista/språkväxlare, backend-felmeddelanden och OS-/startfönsterfiler — utan att lägga till `sv` i projektets "verified/auto-default"-lista om denna kräver mänsklig helgranskning i körande app. Kontrollera även om enhetstester låser specifika strängar/sektioner (t.ex. `expressionFunctions` endast i `english.ts`) eller använder `sv`/`sv-SE` som *"unsupported locale"*-fixture.
- [ ] Projektets `.github/workflows/*.yml` har kontrollerats och dess egna linter/formaterare/i18n-extraktor/mallkompilator/tester/build (t.ex. `@intlify/message-compiler`, `sync-i18n --check`, `Symfony\Component\Yaml\Yaml`, `parseCSV` + `generateTranslations`, `msgcat --use-first` med `wx_locale/sv.po`, `translate.js`) har körts isolerat i Docker (`:ro` + `/tmp/work`) och passerat, och alla lokala arbetskataloger är verifierat `CLEAN`.

## 4. PR & spårbarhet
- [ ] Commits är DCO-signerade (`git commit -s`), helt fria från AI-attributionstrailers (`Co-Authored-By` / `"Generated with …"`), riktade mot rätt målbranch (`main`/`master`/`dev`/`develop`/`edge`), följer ev. `.github/semantic.yml` / `pr-policy.yml`, och branchen innehåller **endast** ändringar för den svenska översättningen.
- [ ] PR-beskrivningen följer projektets PR-mall + [`PR-MALL.md`](PR-MALL.md) med öppen AI-redovisning, nyckeltal, en kort **Före → Efter-tabell** vid kvalitetslyft av befintlig språkfil, exakt vilka verifieringssteg som körts (och vad som inte körts) samt länk till `https://infraverket.eu/oversattningar/`.
- [ ] Eventuella CLA-/ECA-kontroller och automatiska granskningsbotar har kontrollerats direkt efter PR-öppning (verifiera alltid varje bot-fynd mot både `en.json` och källkoden — åtgärda riktiga fel, förklara falsklarm sakligt, håll upstream-brister utanför PR-scope och undvik oändlig bot-pingpong).
- [ ] Programvaruposten i Infraverkets EmDash och i [`README.md`](README.md) är uppdaterad (`sv_translation_enabled`, status, datum, PR-URL och GitHub-URL).
