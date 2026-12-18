# Kvalitetschecklista före Pull Request

Gå igenom hela listan innan en översättning skickas in som PR eller publiceras som språkpaket.

---

## 1. Förkontroll (före arbetet)
- [ ] Kontrollerat att ingen öppen eller nyligen mergad svensk PR redan finns i upstream-repot.
- [ ] Läst `CONTRIBUTING.md` / `AGENTS.md` / `README.md` — projektet tar emot språkbidrag via GitHub PR (inte exklusivt via Weblate/Crowdin/Locize/POEditor/Transifex), kräver inte ett förhandsgodkänt `Ready`-issue först, och tillåter AI-assisterade bidrag.
- [ ] Projektets i18n-format, språk-kod (`sv` vs `sv-SE`) och registreringsställen (språkväxlare, indexfil, konfig) är kartlagda.
- [ ] En kort projektspecifik ordlista (5–20 kärnbegrepp) är framtagen innan översättningen började.

## 2. Kontext & språk (granskningspass)
- [ ] Korta/tvetydiga strängar (1–3 ord, t.ex. *Stock*, *Issue*, *Save*, *Clear*, *Quote*, *Draft*, *Run*, *Match*) har kontrollerats mot källkoden för rätt domän och ordklass (knapp = imperativ, rubrik = substantiv, status = particip), och vid tveksamhet korsrefererade mot projektets norska/danska/tyska/nederländska språkfiler (utan att kopiera tyskt *Sie*/versaler eller nordiska falska vänner).
- [ ] Konsekvent terminologi i hela appen enligt [`ORDLISTA.md`](ORDLISTA.md) + projektets ordlista.
- [ ] Normal svensk versalisering (sentence case) — ingen engelsk Title Case i menyer/knappar.
- [ ] Inga särskrivningar (`användarkonto`, `API-nyckel`, `säkerhetskopiering`).
- [ ] Konsekvent tilltal (*du*) och naturliga felmeddelanden (inte svengelska *"Misslyckades att…"*).
- [ ] Inga produkt- eller varumärkesnamn har översatts, ändrats eller böjts — **inget genitiv-`-s`** på t.ex. programnamn eller tredjepartstjänster (skriv *"API-servern för Open Notebook"*, inte *"Open Notebooks API-server"*).
- [ ] Svensk pluralisering (`one` / `other`) kontrollerad, och opluraliserade inline-räknare (`{count} {t('key')}`) använder en oböjlig svensk form (t.ex. `slutfört`, `misslyckades`, `Valda: {{count}}`) så att `1` aldrig ger pluralfel som `1 slutförda`.
- [ ] Korta knappar, flikar och tabellrubriker har rimlig längd så de inte spräcker layouten (i TUI-program: kontrollera hårdkodade kolumn-/dialogbredder och byte-längdsberoenden i källkoden).
- [ ] Översatta nyckelordslistor som används i regex/matchning (t.ex. bilagepåminnelser) är kontrollerade i källkoden för att undvika delsträngs-falskträffar när ordgränser (`\b`) saknas.
- [ ] Strängar som är identiska med engelska har granskats (endast medvetna undantag som `API`, `OK`, `SSH`, produktnamn).
- [ ] Inga reklaminslag eller ovidkommande texter har lagts in i UI-strängar.

## 3. Teknisk verifiering
- [ ] 100 % nyckelmatchning mot källspråket (inga saknade nycklar, inga extra nycklar, inga ändrade nyckelnamn).
- [ ] Alla platshållare (`{var}`, `{{var}}`, `%s`, `%d`, `:var`, `$t(...)`) finns kvar exakt som i källan.
- [ ] Alla HTML-taggar, Markdown-länkar, escape-tecken (`\n`, `\"`) och ICU-nyckelord (`plural`, `select`, `one`, `other`) är intakta.
- [ ] `python3 scripts/validate_i18n.py --brand "<Produktnamn>"` (eller formatets motsvarande verktyg som `msgfmt --check`) har körts med 0 fel.
- [ ] Filformat (UTF-8 utan BOM, radslut, indentering, avslutande radbrytning, sortering) matchar projektets övriga språkfiler.
- [ ] Svenska är korrekt registrerat i projektets språklista/språkväxlare (om projektet kräver manuell registrering).
- [ ] Projektets `.github/workflows/*.yml` har kontrollerats och dess egna linter/formaterare/i18n-extraktor/tester/build har körts och passerat (inkl. idempotenta diff-kontroller som `locale:extract` och verifiering av att tekniska CSS-/formelvärden i språkfiler inte har översatts).

## 4. PR & spårbarhet
- [ ] Branchen ligger på vår fork under `github.com/Infraverket/<projekt>` och innehåller **endast** ändringar för den svenska översättningen.
- [ ] PR-beskrivningen följer [`PR-MALL.md`](PR-MALL.md) med öppen AI-redovisning, nyckeltal, verifieringssteg och länk till `https://infraverket.eu/oversattningar/`.
- [ ] Programvaruposten i Infraverkets EmDash är uppdaterad (`sv_translation_enabled`, status, datum, PR-URL och GitHub-URL).
