# Metod för AI-assisterad programvaruöversättning till svenska

Den här metoden styr alla översättningar som publiceras under `github.com/Infraverket`. Målet är att varje svensk översättning ska kännas som om den vore skriven för svenska användare av en kunnig tekniker — aldrig som en mekanisk ord-för-ord-översättning — och att varje Pull Request ska vara **lätt och trygg för en maintainer att granska och mergea**.

Metoden bygger på vedertagen svensk programvarupraxis (Svenska datatermgruppen / Rikstermbanken, Microsoft Swedish Localization Style Guide, Svenska GNOME/KDE/`tp-sv`, Språkrådets *Svenska skrivregler*) kombinerat med modern AI-lokalisering (kontextinjicering, domänordlista, flerstegsgranskning och automatisk nyckel-/platshållarvalidering).

---

## Översikt: 6 steg från kandidat till mergad översättning

```text
1. Urval & förkontroll  →  2. Domän- & kontextanalys  →  3. Översättning med ordlista
        ↓                                                           ↓
6. PR / underhåll       ←  5. Automatisk QA & bygge   ←  4. Oberoende granskningspass
```

---

## Steg 1: Urval och förkontroll (innan en enda rad översätts)

Många översättnings-PR:er avvisas inte för att svenskan är dålig, utan för att projektet hanterar översättningar på ett annat sätt. Kontrollera därför **alltid** detta först:

1. **Finns i Infraverkets katalog?** Vi prioriterar aktivt underhållna open source-projekt (OSI-licens) som finns i katalogen på [infraverket.eu](https://infraverket.eu/programvara/).
2. **Kontrollera arkiveringsstatus, värdplattform, målgren och dubbletter:** Verifiera alltid att repot **inte är arkiverat (`isArchived: false`)** innan kloning (annars kan ingen PR öppnas). Verifiera i `README.md`, `CONTRIBUTING.md` och pinnade issues att GitHub-repot inte bara är en **spegel** medan huvudutvecklingen och MR:er sker på **GitLab** (t.ex. RosarioSIS — vi använder då [`gitlab.com/infraverket`](https://gitlab.com/infraverket)) eller Codeberg. Kontrollera rätt målgren (`main`/`master`/`dev`/`develop`), eventuella **centrala i18n-hubbrepon** (t.ex. `storytold/craft-i18n`) och **öppna Pull/Merge Requests** så att vi inte krockar med någon annans pågående svenska PR.
   - **Verifiera verklig källfil och granska befintliga `sv`-filer noga (git-historik + innehåll):** Dubbelkolla vilken engelsk fil som är den riktiga källkoden (`en-US` vs `en-GB` — t.ex. Stirling-PDF där `en-GB` gav en skenbar lucka trots att `sv-SE` redan låg på 99,7 % mot `en-US`). Kör `git log -n 5` på själva språkfilen för att upptäcka dolda bot-synkar (t.ex. `translatewiki.net` i Etherpad eller Transifex-importer i Invoice Ninja som saknar `.tx`/konfigurationsfil i roten). Skilj på en färsk, mänskligt granskad översättning på ~98–99 % (hoppa över — klampa inte in på aktivt community-arbete) och en ofullständig/gammal maskinöversättning — granska även efter **fel språk i filen** (t.ex. nordsamiska `se` i mappen `sv/` i SnappyMail p.g.a. `se`/`SE`-förväxling) och **äldre avvikande engelska** som inte fångas av en enkel exakt-likhetskoll mot dagens `en.json`.
3. **Läs `CONTRIBUTING.md`, `CONTRIBUTE.md`, `AGENTS.md`, `README.md`, `.github/PULL_REQUEST_TEMPLATE.md` och lokala stilguider (`docs/localization.md`, `docs/internationalization.md`, `docs/catalog-format.md`, `SKILL.md`, ADR:er):**
   - **Weblate / Crowdin / Transifex / Translatewiki / Locize / POEditor (även egenhostad i byggskript!):** Om projektet uttryckligen säger (eller har automatiserade synk-commits/-PR:er eller byggskript som `Gruntfile.js` / `Makefile` med `translate.<projekt>.org` som visar) att språkfiler hanteras via en extern eller egenhostad lokaliseringsplattform (t.ex. Crowdin, Locize, POEditor, Transifex, Translatewiki, Weblate), skicka **inte** en manuell GitHub-PR med språkfiler — den riskerar att skrivas över av botar eller avvisas (och äldre kvarlämnade `data/i18n/`-mappar kan vara död legacy-kod medan live-appen hämtar `l10n` från Weblate, t.ex. GlobaLeaks). Kontrollera också `.github/workflows/` efter externa contributor-gater som `pr-vouch.yml` / `VOUCHED.td`. Antingen bidrar vi på deras översättningsplattform, eller väljer ett annat projekt.
   - **Pausade eller stängda externa PR:er:** Vissa projekt tar bara emot PR:er från kärnteamet och ber externa bidragsgivare öppna ett **GitHub-issue** i stället (t.ex. *Vibe* i `CONTRIBUTE.md`, *Documenso* i `CONTRIBUTING.md`). Öppna då **aldrig** en oombedd PR — om projektet aktivt välkomnar översättnings-issues (som *Vibe* och *OpenClockwork*), lägg vår färdigverifierade språkfil på en ren branch i `Infraverket/<projekt>` och öppna ett tydligt issue med före/efter-tabell samt direktlänk till diff och råfil.
   - **AI-policy (även utanför repot) & rena commits:** Om projektet uttryckligen förbjuder AI-assisterade bidrag — i `CONTRIBUTING.md`, `AGENTS.md` **eller** på projektets webbplats (t.ex. `no-ai-please` eller *Forgejos* AI Agreement) — respektera det helt och gå vidare till nästa kandidat. Flera projekt som *tillåter* granskat AI-stöd har CI-kontroller som blockerar AI-trailers i git-commits (t.ex. *Stratas* `pr-policy.yml`, *Miniflux*, *Vibe*): lägg **aldrig** `Co-Authored-By` eller `"Generated with …"` i commit-meddelanden — använd enbart mänsklig DCO (`git commit -s`) och lägg vår öppna AI-redovisning i PR-beskrivningen.
   - **Juridisk och regulatorisk text:** Undvik att förvalta tunga juridiska eller regulatoriska översättningar (t.ex. e-signatur-/eIDAS-avtalstexter i *Documenso*) i omergade forkar om upstream inte aktivt tar in och granskar språket.
   - **PR-metadata-kontroller i CI:** Skanna `.github/workflows/*.yml`, `.github/semantic.yml` (`titleAndCommits: true` — kräver conventional commits i både PR-titel och varje commit, t.ex. Hoppscotch) och ev. `scripts/checks/` (t.ex. `pr-metadata.mjs`) efter strikta regler för PR-titlar (vissa projekt förbjuder `feat(i18n):`-prefix), obligatoriska `##`-rubriker i exakt ordning, samt krav på länkat GitHub-issue med minsta ordantal (`Fixes #<nr>`, t.ex. OpenMetadata).
   - **Issue-first / Ready-gate & ECA/CLA?** Skilj på vanliga issue-länkkrav (där vi kan öppna issue + länkad PR direkt, t.ex. OpenMetadata) och strikta **Ready-gater** som blockerar PR:er tills maintainers satt etiketten `Ready`/`ready-for-dev` eller kräver människoskriven `HUMAN:`-sektion och skärmdump (t.ex. Goose, OpenHands) — öppna i det senare fallet ett välavgränsat Feature-issue med länk till vår färdigverifierade fork-branch och invänta godkännande. Notera också krav på externa avtal som **Eclipse ECA** (t.ex. Eclipse Theia) eller CLA.
   - **Målgren, stilregler & attribuering:** Notera om PR:er måste riktas mot `dev`/`develop`/`edge` (t.ex. SiYuan, Grav, Easy!Appointments, FreshRSS), om projektet har egna do-not-translate-listor (t.ex. produkttermer som `Active Cycles` eller enhetsnamn som `Anarlog Camera`), regler mot emoji/utropstecken, eller krav på att registrera utkast/attribuering (`ATTRIBUTION.md`, ADR för Drafts). Om `AGENTS.md` innehåller en regel för automatiska ifyllnadsjobb (t.ex. *"Only fill empty values"* i RustDesk) som automatiska botar läser bokstavligt, förklara kort i PR-beskrivningen att PR:en är en avsiktlig kvalitetsöversyn som rättar trasiga befintliga strängar.
4. **Befintligt i18n-ramverk och språkunderhåll:** Börja alltid med projekt som redan har en ren språkfilsstruktur (t.ex. JSON, YAML, `.po`/gettext, Fluent `.ftl`, `i18next`, `vue-i18n`, `next-intl`) och en tydlig språkväxlare. Vi bygger inte om källkodens arkitektur i ett översättningsbidrag.
   - **Föredra halvfärdiga befintliga `sv`-filer eller projekt med 5+ språk:** Komplettering och kvalitetslyft av redan inkopplade men ofullständiga/maskinöversatta svenska filer har högst och snabbast merge-frekvens (t.ex. SurveyJS, MeshCentral och OpenMetadata mergades samma dag), eftersom underhållsbördan redan är accepterad. För helt nya språk, föredra projekt med 5+ befintliga språk och kontrollera nyligen mergade språk-PR:er (`gh pr list --state merged --search "i18n OR locale OR translation"`) som bekräftar att projektet tar emot direkta community-PR:er.
5. **Rimlig omfattning:** Börja gärna med projekt på ca **150–2 500 strängar** (eller avgränsade moduler) där vi kan verifiera varenda fil och sammanhang noggrant, snarare än 30 000-strängars monoliter på dag ett.
6. **Aktivitet:** Kontrollera att projektet faktiskt mergear PR:er (t.ex. commits/merges senaste 90 dagarna).

---

## Steg 2: Domän- och kontextanalys (botemedlet mot "stock → aktie")

Det absolut vanligaste felet vid AI- och maskinöversättning är **kontextlöshet**: ett isolerat engelskt ord kan betyda helt olika saker beroende på både **domän** och **UI-roll**.

Innan översättningen börjar gör vi därför alltid två saker:

### A. Projektspecifik mini-ordlista (5–20 nyckelbegrepp)
Läs projektets README, dokumentation och huvudskärmar och definiera projektets centrala domänord **innan** strängarna översätts:
- Vad heter kärnobjekten i just den här produkten? (t.ex. *Vault*, *Board*, *Stack*, *Monitor*, *Bookmark*, *Item*, *Inventory*, *Stock*, *Issue*, *Ticket*, *Agent*, *Skill*, *Node*, *Feed*.)
- Vilka begrepp ska översättas konsekvent genom hela appen, och vilka egennamn/facktermer ska stå kvar på engelska?
- Spara den projektspecifika ordlistan i arbetsanteckningarna (eller i vår fork under `SVENSKA-ORDLISTA.md` om den inte stör upstream-diffen).

### B. Slå upp tvetydiga korta strängar i källkoden
När en sträng bara består av 1–3 ord (t.ex. `"Stock"`, `"Run"`, `"Clear"`, `"Match"`, `"Post"`, `"Log"`, `"Share"`, `"Pin"`, `"Save"`, `"Close"`, `"Draft"`, `"Home"`, `"Status"`, `"Default"`):
- **Gissa aldrig.** Sök upp nyckeln i källkoden (`rg "<nyckel>"`) och se vilken komponent den sitter i:
  - Är det en **knapp** (imperativ: *Spara*, *Kör*, *Rensa*, *Stäng*)?
  - Är det en **rubrik/flik/kolumn** (substantiv: *Lager*, *Utkast*, *Start*, *Logg*)?
  - Är det ett **tillstånd/adjektiv** (perfekt particip: *Sparad*, *Stängd*, *Fäst*, *Arkiverad*)?
  - Är det ett **verb i pågående form** (*Sparar…*, *Laddar…*)?

### C. Korsreferera mot syskonspråk (`nb`/`no`, `da`, `de`, `nl`) och skaparens modersmål
Om projektet redan har välskrivna översättningar på **norska (`nb`/`no`)**, **danska (`da`)**, **tyska (`de`)**, **nederländska (`nl`)** — eller om **projektets skapare själv underhåller en annan språkfil** (t.ex. `fr_FR` i RosarioSIS) — använd dem gärna som **kompass vid osäkerhet** (tillsammans med engelskan och källkoden):
- **Bra för:** att snabbt se vilken domänbetydelse ett tvetydigt engelskt ord har (t.ex. *Stock*, *Quote*, *Base Grading Scale*, *Hide Headers*, *Poll completed*), vilka tekniska facktermer eller syntaxexempel (t.ex. `<keyid>:<secret>#<instanceid>`, `Token`, `Webhook`) som europeiska språk normalt lämnar oöversatta, hur opluraliserade räknare lösts utan kodändringar, samt hur långa sammansatta etiketter hanteras i trånga menyer. Skaparens egen språkfil avslöjar ofta exakt avsikt tydligare än den engelska källtexten.
- **Viktiga fallgropar (kopiera aldrig blint!):**
  - **Bedöm referensfilens kvalitet först:** Vissa projekt har gamla eller maskinöversatta `da`/`nb`/`de`-filer — stäm alltid av mot källkoden om något verkar skumt.
  - **Tyska stilskillnader:** Tyska använder stor bokstav på alla substantiv och ofta formellt *Sie*, medan svenska använder *sentence case* och modernt *du*. Tyskan översätter ibland engelska IT-termer mer bokstavligt än vad svenska användare är vana vid.
  - **Nordiska falska vänner och läckage:** Se upp med t.ex. danska/norska *rart* (konstigt), *rolig* (lugn), danska *frokost* (lunch), *gem* (spara), *vedhæft* (bifoga), *indbakke/udbakke* (inkorg/utkorg), *nøglering* (nyckelring), *indstilling* (inställning), *kladde* (utkast), *dokumenterer* (dokumenterar) samt norska *lagre* (spara) / *slette* (ta bort) och bokstäverna `æ`/`ø`. Referensspråket ger **betydelsen**, men ordvalet ska alltid bli naturlig svenska.

### D. Kartlägg hela språkkopplingen och körningskompositionen
Innan översättningen anses klar, spåra hur en befintlig referensspråkkod (t.ex. `de` / `de_DE` / `nb`) är inkopplad genom hela kodbasen:
- **Körningskomponerade strängar och delade mallar:** Kontrollera hur strängar sätts ihop i kod. Om en platshållare som `%@` kan vara tom får texten inte lämna en hängande preposition (*"Från "* — använd hellre kolon *"Från:"* eller kolla `if`-grenarna). Om ett verb eller en ångra-etikett klistras direkt före ett objektnamn (*"Ändra längd på "* + `{objekt}`), formulera strängen så att ordföljden fungerar på svenska. När en delad bekräftelsemall (t.ex. `Are you sure you want to %s that %s?`) anropas från dussintals ställen med olika fraser, korskontrollera **alla** anrop innan mallen ändras. Om samma nyckel delas mellan två vyer (t.ex. `cash` i både balansräkning och kassabok, eller `Due` i både fakturering och skoluppgifter), välj en neutral svensk term (*"Kontant"*, *"Sista datum"*) som fungerar på båda ställena.
- **Funktionella källkodskrav i UI-strängar:** Kontrollera i källkoden om en översatt sträng påverkar appens beteende:
  - *Datumtolkare med naturligt språk:* Om en parser (t.ex. `chrono.parseDate` i Logseq) bara förstår engelska ska platshållaren inte lura användaren med `"t.ex. Nästa vecka"` — skriv `"t.ex. \"Next week\" (på engelska)"`.
  - *Slash-kommandon och nyckelord:* Kontrollera om kommandon som `"/cloze"` är hårdkodade på engelska eller registreras via den översatta nyckeln (t.ex. `"/Lucktext"`).
  - *Dynamiska `{time}`-värden:* Om `{time}` kan innehålla både klockslag *och* datum (t.ex. `Intl.DateTimeFormat` med `dateStyle` + `timeStyle`), sätt inte `"kl. {time}"` framför (som ger `"kl. 20 dec. 2026 14:30"`) — skriv `"Försöker igen {time}"`.
  - *Hårdkodade engelska `str_replace`-markörer:* I äldre PHP-kod kan skenbara markörer (t.ex. `%g`/`%h` utan `php-format`-flagga) bytas mot hårdkodade engelska `he/she`/`his/her` — omformulera då könsneutralt utan dem efter källkodsverifiering.
  - *Översatta platshållare, `:placeholder:s`-kollisioner, CLI-flaggor, läckta LLM-prompter, glömda språknamn och säkerhetstext i befintliga `sv`-filer:* Vid kvalitetslyft av äldre svenska filer, skanna alltid efter tidigare maskinöversatta platshållare (t.ex. `{{typ}}` för `{{type}}`, `:datum @ :tid` för `:date @ :time`, `:fält` för `:field`), Laravel-kollisioner av typen `:person:s` / `PHP:s` (omformulera med preposition), översatta CLI-flaggor eller MIME-typer (`--relationer`, `bild/*, program/pdf`), läckta auto-översättningsprompter (t.ex. i `Payload CMS`), glömt eget språknamn (`languageswedish: "Swedish"` i `Vibe`), föråldrade/inverterade hjälptexter efter kodändringar (`regeneratePairingCodeInfo` i `Vibe`), borttappade säkerhetsformuleringar (t.ex. anti-enumeration `"If you have an account"` i inloggningsflöden) samt inverterade betydelser (*"No new alerts"* → *"Nu kommer nya varningar"*, *"Click to upgrade"* → *"Klicka för att nedgradera"*, *"Write-only"* → *"Skrivskyddad"*).
  - *UI-påhäng, `date()`-escaping, `%%` och fransk `default`-pluralregel:* Kontrollera i komponenter om koden själv lägger till `"..."` efter `Laddar`/`Kopierar` (undvik `"Laddar......"` som i *Payload CMS*) eller stoppar in en redan böjd sträng i `New {type}` (undvik `"Ny Ny mapp"` som i *RustFS Console*). I PHP-appar där månadsnamn skickas till `date()` (t.ex. *FreshRSS*), escapa varje bokstav (`\j\a\n\u\a\r\i`, `\k\l\.`); i Go-mallar med `fmt.Sprintf` (t.ex. *Miniflux*), bevara dubbla `90%%`. Kontrollera också pluralkoden i Go/PHP (`plural.go` / `plurals.php`) — många projekt har fransk `default` (`n > 1`), så registrera svenska explicit på CLDR-regeln **`n != 1`** (`0 artiklar`, `1 artikel`, `2 artiklar`).
  - *Svensk typografi i inbyggda formaterare:* När projektet har egna tal-/procent-/felformaterare i kod (t.ex. *Strata*), konfigurera svenska med hårt mellanslag (`\u{a0}`) i tusental och före `%` (`1 234,5`, `42 %`), decimalkomma `,`, gemena månads- och veckodagsnamn samt gemen begynnelsebokstav efter kolon i sammansatta felmeddelanden (`"Kunde inte öppna: åtkomst nekad"`, med bevarade akronymer som `HTTP`).
  - *Språkkompletteringsmetadata och sekundära kataloger:* Kontrollera om repot lagrar språkens täckningsgrad i en metadatafil (t.ex. `i18n-completenesses.json` i AFFiNE), har separata native-overlay-filer utanför `.po` (t.ex. `i18n_native_overlay.rs` i *Anarlog*) eller har kompletterande ramverkskataloger (t.ex. `resources/lang/sv/*.php` i Laravel-appar som FreeScout, CodeIgniter-filer i Easy!Appointments, eller `extensions/*/locale/sv.js` i SVGEdit) som tidigare saknades eller var dåligt översatta.
- **Verifiera faktiskt ICU-stöd innan du kopierar ICU-syntax:** Bara för att `en.json` råkar innehålla `{count, plural, one {...} other {...}}` betyder det inte säkert att appens i18n-bibliotek har laddat en ICU-parser. Sök i källkoden efter `i18next-icu` / `IntlMessageFormat` — saknas stöd visas rå ICU-syntax för användaren, och då måste vi antingen välja en opluraliserad svensk formulering (t.ex. *"Tillgängliga inställningar: {{count}}"*) eller anpassa oss till ramverkets faktiska pluralnycklar (`_one`/`_other`).
- **Hitta alla kopplingspunkter utanför huvudfilen:** Grep:a efter `de` / `de-DE` / `de_DE` för att inte missa backend-felkartor (t.ex. `LLM_ERROR_MESSAGES`), Electron-startfönster/boot-strängar, macOS `Info.plist`, Windows/Mac-teckensnitts-ID:n (`0x041d` / `5`), e2e-regexar, datum-/tidsformat och språkdetektorer i e-post-/citatparsrar (t.ex. svenska `"bifogas"` utöver `"bifogad"`/`"bifogat"`).
- **Unicode-skiftlägesokänslighet för `Å`/`Ä`/`Ö`:** När vi lägger till svenska nyckelord i parsers/matchare (t.ex. Rust/Go/JS), använd **aldrig** ASCII-only `eq_ignore_ascii_case` — använd Unicode-medveten skiftlägesjämförelse (`to_lowercase()` / `casefold()`) så att `"Ämne:"`, `"Återställ"` och `"Överför"` matchar korrekt.
- **Låsta nycklar, förbjudna sektioner och namnkollisioner:** Kontrollera befintliga lokaliseringstester innan ändring — vissa sviter förbjuder hela sektioner i icke-engelska filer (t.ex. `expressionFunctions` endast i `english.ts` i SurveyJS) eller låser specifika svenska värden (t.ex. `completeText === "Slutför"`). I kontoplaner och kategoriträd (t.ex. Frappe Books `standardCOA.ts`), verifiera dessutom att översatta namn inte skapar dubblettkollisioner på svenska.
- **Rå stränginjektion, egna parsrar och inbäddad syntax:** Kontrollera hur översättningar laddas och kompileras:
  - *Rå JS-injektion:* Verktyg som klistrar in översättningar direkt i `"..."` (t.ex. MeshCentral `translate.js`) kraschar på oescapade `"` och tappade dubbla `\\` (t.ex. `HKEY_LOCAL_MACHINE\\\\Software`).
  - *Egna CSV-parsrar:* Enkla CSV-parsrar kan ha buggar kring inbäddade ASCII-`"` (t.ex. Frappe Books `csvParser.ts`) — undvik ASCII-`"` i CSV-översättningar (använd typografiska `”…”`) och testa round-trip med projektets egen parser.
  - *Inbäddad YAML/frontmatter:* Översätt **aldrig** maskinläsbara nycklar som `title: %1$s` i felmallar (t.ex. Grav Core `FRONTMATTER_ERROR_PAGE`) och bevara radbrytningar och YAML 1.1-citerade nycklar (`'YES'`/`'NO'`).
  - *Inledande/avslutande blanksteg:* Bevara avsiktliga blanksteg i inline-fragment (t.ex. `" + CIRA"`, `"ERROR: "`, `"Move to folder "`) så att sammansatta strängar inte klistras ihop.
- **Multispråkskataloger i en enda fil:** När alla språk delar samma fil (t.ex. MeshCentral `translate/translate.json`), rör **enbart** `"sv"`-fälten och verifiera programmatiskt att 0 icke-`sv`-fält har ändrats. Följ projektets konvention för genererade filer (committa t.ex. inte auto-genererade `views/translations/*`, men generera dem alltid i Docker för att verifiera kompileringen).
- **Lägg inte till `sv` i `VERIFIED_LANGS` / automatiska standardspråkslistor:** Om ett projekt har en separat lista för modersmålsverifierade språk som väljs automatiskt baserat på OS-språk (t.ex. `VERIFIED_LANGS`), låt bli att lägga in `sv` där förrän en mänsklig granskare eller maintainer ber om det. Ta däremot bort gamla `[Auto-translated]`-kommentarer i befintliga filer (t.ex. SurveyJS) när varje markerad sträng har granskats och kvalitetssäkrats.

---

## Steg 3: Översättning i strukturerade pass (med ordlista)

Översätt **fil för fil** eller **namnrymd för namnrymd** (aldrig bara slänga en hel gigantisk fil i en enda oprecis prompt), med:
1. Grundordlistan ([`ORDLISTA.md`](ORDLISTA.md)) + projektets egen mini-ordlista som styrande regler.
2. Svenska stilregler:
   - **Normal svensk versalisering (sentence case):** *"Skapa ny användare"*, **inte** engelsk Title Case (*"Skapa Ny Användare"*).
   - **Korrekta sammanskrivningar:** *"användargränssnitt"*, *"säkerhetskopiering"*, *"lösenordshanterare"*, *"behörighetsinställningar"* — aldrig engelsk särskrivning.
   - **Du-tilltal:** Naturligt, sakligt, modernt svenskt *du* (inte stelt *Ni* eller onödigt krånglig passiv form).
   - **Imperativ i knappar och åtgärder:** *Spara*, *Avbryt*, *Ta bort*, *Kopiera*, *Lägg till*, *Uppdatera*.
   - **Raka, begripliga felmeddelanden:** Tydligt vad som gick fel och vad användaren kan göra — ingen robotisk svengelska.
   - **Längdmedvetenhet:** Svenska blir ofta 15–25 % längre än engelska. I trånga knappar, tabellhuvuden och sidomenyer väljer vi en kort, naturlig svensk formulering framför en ordagrann men lång.
   - **Ändra eller böj aldrig produkt- och varumärkesnamn — inte ens svenskt genitiv-`-s`:** Grundnamnet på programvaran och tredjepartstjänster måste alltid vara 100 % exakt (`Open Notebook`, `Docling`, `GitHub`, `Docker`). Skriv **aldrig** *"Open Notebooks API-server"*, *"Doclings standardprompt"* eller *"GitHubs anropsgränser"* — det både förändrar varumärket och flaggas ofta som stavfel i kodgranskningar. Använd i stället prepositionsuttryck (*"API-servern för Open Notebook"*, *"standardprompten i Docling"*, *"anropsgränserna hos GitHub"*) eller sammansättning med bindestreck (*"GitHub-arkiv"*).
   - **Opluraliserade räknaretiketter (`{count} {t('key')}`):** Många engelska gränssnitt lägger ett tal direkt före en enkel översättningsnyckel utan pluralhantering (t.ex. `{completed} {t('common.completed')}` eller `"{{count}} selected"`), eftersom engelska particip är oböjliga. Använd **aldrig** en svensk pluralform som blir grammatiskt fel vid `1` (*"1 slutförda"*, *"1 valda"*). Välj en **oböjlig svensk form** som fungerar lika bra för `0`, `1` och flera (t.ex. neutrum/supinum `"slutfört"`, verb `"misslyckades"`, eller prefix `"Valda: {{count}}"`), så undviker vi dessutom att behöva ändra delade upstream-komponenter och alla andra språk i en avgränsad språk-PR.
3. **Orörda tekniska markörer:**
   - Platshållare: `{name}`, `{{count}}`, `%s`, `%1$s`, `$t(key)`, `:count` — **får aldrig översättas eller tappas bort**.
   - ICU MessageFormat-nyckelord: `plural`, `select`, `one`, `other`, `=0` — **får aldrig översättas** (svenska använder `one` och `other`, men behåll eventuella explicita `=0` om källan har dem!).
   - HTML-taggar, Markdown-länkar, escape-sekvenser (`\n`, `\"`), kortkommandon (`&File` / `_File` i gettext) och URL:er lämnas tekniskt intakta.

---

## Steg 4: Oberoende granskningspass (kritikloop)

När utkastet är klart görs ett separat **gransknings- och korrekturläsningspass** där fokus inte är att översätta utan att **leta fel**:

1. **Ordlistekoll:** Översätts samma engelska kärnterm likadant överallt i appen? (Inte *arbetsyta* på ett ställe, *arbetsområde* på nästa och *workspace* på tredje.)
2. **Falska vänner & svengelska:** Skanna särskilt efter klassiska fallgropar ur [`ORDLISTA.md`](ORDLISTA.md) (*actually → egentligen*, *eventually → så småningom*, *stock → lager*, *library → bibliotek*, *directory → katalog*, *support → stöd*, *invalid → ogiltig*, *failed to → det gick inte att / kunde inte*).
3. **Särskrivningar, varumärken och böjningsfel:** Kontrollera sammansatta ord, en/ett-kongruens (*en mapp / ett konto*, *ingen / inget / inga*), att **inga produkt- eller varumärkesnamn har fått genitiv-`-s`**, samt att opluraliserade räknaretiketter (`{count} ...`) fungerar grammatiskt även när antalet är `1`.
4. **Kontextkoll av korta knappar och menyer:** Läs alla 1–2-ordssträngar i ett svep — felöversättningar som *stock → aktie* eller *save → rädda* avslöjas direkt när man granskar dem med domänglasögon. Jämför gärna tveksamma nycklar mot projektets norska, danska eller tyska språkfil om en pålitlig sådan finns.
5. **Kvarlämnad engelska:** Kontrollera alla strängar som är identiska med engelska — ska de verkligen vara oförändrade (t.ex. `API`, `OK`, `SSH`, produktnamn) eller råkade något missas?

---

## Steg 5: Teknisk validering och bygge

Innan något committas körs alltid:

1. **Vårt valideringsskript** (för JSON-kataloger):
   ```bash
   python3 scripts/validate_i18n.py <en.json> <sv.json> --brand "<Produktnamn>"
   ```
   Kontrollerar 100 % nyckelmatchning, bevarade platshållare, balanserade HTML/Markdown-taggar, tomma värden, förbjudet genitiv-`-s` på varumärken/produktnamn, opluraliserade räknaretiketter, nordiskt ordläckage (`[NORDISKT LÄCKAGE]`), identiska strängar och längdavvikelser.
2. **Format- och projektspecifika kontroller i isolerad Docker-miljö:**
   - `.po`/gettext & Lingui: `msgfmt --check --check-format sv.po` (och för **Lingui**-kataloger: flerradig `msgstr` ska börja direkt på `msgstr "rad 1\n"`, *inte* GNU-stilen `msgstr ""\n"rad 1\n"` — kör alltid `intl:compile` och projektets katalogtester). Om CMake/bygget slår ihop med `wx_locale/sv.po` (t.ex. PrusaSlicer), simulera även `msgcat --use-first` + `msgfmt --check` i Docker och verifiera kompilerade `.mo`-filer.
   - **Vue I18n / Paraglide-JS v2 / i18next / multispråksgeneratorer:** Kompilera Vue I18n-kataloger med `@intlify/message-compiler` (fångar oescapade `@`/`{`/`}`/`|`), kompilera Paraglide v2-kataloger med `paraglide-js compile` och kontrollera exakt typparitet för pluralarrayer (`declarations`/`selectors`/`match`, t.ex. CISO Assistant) samt formatering med projektets riktiga `prettier --check` (Python `json.dumps` radbryter korta arrayer annorlunda än Prettier!), kör projektets egen synkkontroll (`sync-i18n --check`, `check-translation-completeness`) och kör eventuella mallkompilatorer (`node translate.js translateall ... sv` i MeshCentral).
   - **YAML & CSV:** Validera YAML med projektets riktiga parser (t.ex. `Symfony\Component\Yaml\Yaml` i PHP för Grav) inklusive **nyckel-, ordnings- och typparitet** (strängar, listor, kartor). Validera CSV med både projektets egen `parseCSV` och strängextraktor (`generateTranslations.ts`) för 100 % radidentitet.
   - **Snabbrörlig `main`-gren:** I mycket aktiva projekt kan nya källsträngar mergas minuter efter att vi forkat. Om CI:s katalogtest flaggar en ny nyckel, synka in senaste `main` och lägg till översättningen direkt.
   - Projektets egna i18n-tester, linter (`eslint`, `prettier`, `oxlint`, `cargo fmt --check`, `cargo clippy`, `ruff`), typkontroll och build-kommando (och språkregistrering i t.ex. språklistan/indexfilen så att svenska faktiskt går att välja i UI!).
   - **Docker-isolering (håll host-repot rent):** Kör tunga bygg- och teststeg i tillfälliga containrar (`docker run --rm`) med repot monterat skrivskyddat (`:ro`) kopierat till `/tmp/work` (eller med separata tillfälliga Docker-volymer för `node_modules` / `target` som rensas efteråt), så att host-katalogen förblir 100 % `CLEAN`.
   - **Rapportera bara kontroller som faktiskt har körts:** Skriv aldrig i PR-beskrivningen att ett bygge eller test gick grönt om det inte kördes mot slutliga committen.
   - **Verifiera nya tester noga:** Om vi lägger till enhetstester (t.ex. för datum- och tidslokal eller språkkartor), kontrollera att testet faktiskt har assertions för **varje beteende** som testnamnet lovar (t.ex. både datumformatering *och* relativ tidssträng som `formatDistanceStrict`).
3. **Visuell kontroll där möjligt:** Om appen går att köra lokalt i en container/dev-server, starta den med svenska valt och klicka igenom huvudvyer, inställningar och dialoger för att fånga kapade knappar och radbrytningar.

---

## Steg 6: Pull Request, etikett och långsiktigt underhåll

1. **Fork, branch, målgren och DCO:**
   - Arbeta på en tydlig branch som följer projektets branchprefix (t.ex. `feat/swedish-translation`, `feature/swedish-translation` eller `i18n/add-swedish`) riktad mot rätt målgren (`main`, `master` eller `dev`).
   - Signera alltid commits med DCO (`git commit -s`).
   - **GitHub-begränsning för organisationsforkar:** GitHub stöder inte *"Allow edits by maintainers"* (`maintainer_can_modify`) på forkar ägda av en organisation (`github.com/Infraverket/*`). Om en maintainer vill kunna pusha direkt till PR-branchen kan vi antingen snabbt applicera och pusha deras ändring åt dem, öppna/speglingspusha från ett personligt konto, eller låta dem hämta in branchen lokalt.
2. **En språk-PR = bara svenska.** Blanda aldrig in refaktorering, formatering av andras filer eller fler språk.
3. **Tydlig, ödmjuk PR-beskrivning** (se [`PR-MALL.md`](PR-MALL.md)):
   - Antal översatta nycklar / filer
   - Vilka kontroller som faktiskt körts och gått grönt
   - Öppen redovisning av AI-stöd + kontext-/ordlistegranskning
   - Kort, smakfull rad om att bidraget kommer från Infraverkets svenska översättningsinitiativ (Claes Norin / Norin Media AB) med länk till `https://infraverket.eu/oversattningar/`
4. **CLA, automatiska granskningsbotar och maintainer-svar:**
   - **CLA direkt vid PR-öppning:** Kolla direkt efter att PR:en öppnats om en CLA-bot (t.ex. CLAassistant / EasyCLA) kräver signering.
   - **Verifiera bot-fynd mot källkoden & undvik bot-pingpong:** Automatiska granskningsbotar (CodeRabbit, Devin, Greptile, Gitar, SonarQubeCloud, GitGuardian) hittar ofta riktiga buggar (t.ex. trasig ICU-syntax, oöversatta slash-kommandon, felaktiga datumexempel eller saknad backend-felkarta), men producerar också **falsklarm** — t.ex. när SonarQube gissar min-längd utifrån nyckelnamnet `.error.min` trots att komponenten validerar `.max(50)` och `en.json` säger max 50, eller när GitGuardian flaggar en vanlig översättningsnyckel. Slå alltid upp både `en.json` och källkoden före ändring, håll befintliga upstream-brister (som orelaterade komponenter utan `.locale(language)`) utanför språk-PR:ens scope, och **stoppa oändlig bot-pingpong** om en AI-bot börjar generera allt mer krystade syntetiska kantfall efter 1–2 rundor — invänta hellre mänsklig maintainer-granskning.
   - **Svara mänskligt och lyhört på review-kommentarer.** Argumentera aldrig med auto-genererade svar; justera hellre snabbt efter maintainerns stil och önskemål.
5. **Om en PR dröjer eller aldrig mergas:**
   - Låt forken/språkpaketet ligga kvar rent under `github.com/Infraverket/<projekt>` med en kort `SVENSKA.md` (på en separat doc-branch eller i ett separat språkpaket-repo, så upstream-PR:ens diff hålls 100 % ren!) som visar hur svenska användare kan använda översättningen manuellt.
6. **Uppdatera Infraverket:**
   - Kryssa i översättningen på programvaruposten i EmDash (status `submitted` + datum + länkar).
   - När PR:en mergats: uppdatera till `merged` + merge-datum, och uppdatera `swedish_interface` när första officiella releasen med svenskan har släppts.
