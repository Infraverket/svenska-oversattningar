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
2. **Saknas svenska (eller är täckningen låg)?** Kontrollera rätt målgren (`main`/`master` eller `dev`), eventuella **centrala i18n-hubbrepon** (t.ex. `storytold/craft-i18n` som äger översättningarna för flera appar) och **öppna Pull Requests** så att vi inte krockar med någon annans pågående svenska PR.
   - **Granska befintliga `sv`-filer noga (git-historik + kvalitet):** Om svenska redan finns, skilj på en färsk, mänskligt granskad översättning på ~98–99 % (hoppa över — klampa inte in på aktivt community-arbete) och en gammal, trasig maskinöversättning full av svengelska eller danska/norska rester (värd en noggrann omskrivning).
3. **Läs `CONTRIBUTING.md`, `AGENTS.md`, `README.md`, `.github/PULL_REQUEST_TEMPLATE.md` och lokala stilguider (`docs/localization.md`, `docs/catalog-format.md`, `SKILL.md`, ADR:er):**
   - **Weblate / Crowdin / Transifex / Locize / POEditor?** Om projektet uttryckligen säger (eller har automatiserade synk-PR:er som visar) att språkfiler hanteras via en extern lokaliseringsplattform (t.ex. Crowdin, Locize, POEditor, Weblate, Transifex), skicka **inte** en manuell GitHub-PR med språkfiler — den riskerar att skrivas över av botar eller avvisas. Antingen bidrar vi på deras översättningsplattform, eller väljer ett annat projekt.
   - **AI-policy?** Om projektet uttryckligen förbjuder AI-assisterade bidrag, respektera det helt och gå vidare till nästa kandidat.
   - **Issue-first / Ready-gate?** Vissa projekt (t.ex. Goose) stänger PR:er som inte implementerar ett förhandsgodkänt (`Ready`) issue. Öppna alltid ett issue först och invänta godkännande när projektets regler kräver det.
   - **Målgren, stilregler & attribuering:** Notera om PR:er måste riktas mot `dev` (t.ex. SiYuan), om projektet har egna do-not-translate-listor (t.ex. produkttermer som `Active Cycles`), regler mot emoji/utropstecken, eller krav på att registrera utkast/attribuering (`ATTRIBUTION.md`, ADR för Drafts).
4. **Befintligt i18n-ramverk och språkunderhåll:** Börja alltid med projekt som redan har en ren språkfilsstruktur (t.ex. JSON, YAML, `.po`/gettext, Fluent `.ftl`, `i18next`, `vue-i18n`, `next-intl`) och en tydlig språkväxlare. Vi bygger inte om källkodens arkitektur i ett översättningsbidrag.
   - **Föredra projekt med 5+ befintliga språk (eller en påbörjad `sv`-fil):** Projekt som bara har 2–3 kärnspråk (t.ex. engelska + franska/tyska) kan medvetet vilja begränsa antalet språk för att slippa långsiktigt underhåll av dokumentmallar och dokumentation. Kontrollera gärna historiken för nyligen mergade språk-PR:er (`gh pr list --state merged --search "i18n OR locale OR translation"`) som bekräftar att projektet faktiskt tar emot nya community-språk.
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

### C. Korsreferera mot nordiska och germanska syskonspråk (`nb`/`no`, `da`, `de`, `nl`)
Om projektet redan har välskrivna översättningar på **norska (`nb`/`no`)**, **danska (`da`)**, **tyska (`de`)** eller **nederländska (`nl`)**, använd dem gärna som **kompass vid osäkerhet** (tillsammans med engelskan och källkoden):
- **Bra för:** att snabbt se vilken domänbetydelse ett tvetydigt engelskt ord har (t.ex. *Stock*, *Quote*, *Prune*, *Forget*, *Lead*), vilka tekniska facktermer eller syntaxexempel (t.ex. `<keyid>:<secret>#<instanceid>`, `Token`, `Webhook`) som europeiska språk normalt lämnar oöversatta, hur opluraliserade räknare lösts utan kodändringar, samt hur långa sammansatta etiketter hanteras i trånga menyer.
- **Viktiga fallgropar (kopiera aldrig blint!):**
  - **Bedöm referensfilens kvalitet först:** Vissa projekt har gamla eller maskinöversatta `da`/`nb`/`de`-filer — stäm alltid av mot källkoden om något verkar skumt.
  - **Tyska stilskillnader:** Tyska använder stor bokstav på alla substantiv och ofta formellt *Sie*, medan svenska använder *sentence case* och modernt *du*. Tyskan översätter ibland engelska IT-termer mer bokstavligt än vad svenska användare är vana vid.
  - **Nordiska falska vänner och läckage:** Se upp med t.ex. danska/norska *rart* (konstigt), *rolig* (lugn), danska *frokost* (lunch), *gem* (spara), *vedhæft* (bifoga), *indbakke/udbakke* (inkorg/utkorg), *nøglering* (nyckelring), *indstilling* (inställning), *kladde* (utkast), *dokumenterer* (dokumenterar) samt norska *lagre* (spara) / *slette* (ta bort) och bokstäverna `æ`/`ø`. Referensspråket ger **betydelsen**, men ordvalet ska alltid bli naturlig svenska.

### D. Kartlägg hela språkkopplingen och körningskompositionen
Innan översättningen anses klar, spåra hur en befintlig referensspråkkod (t.ex. `de` / `de_DE` / `nb`) är inkopplad genom hela kodbasen:
- **Körningskomponerade strängar (runtime composition):** Kontrollera hur strängar sätts ihop i kod. Om en platshållare som `%@` kan vara tom får texten inte lämna en hängande preposition (*"Från "* — använd hellre kolon *"Från:"* eller kolla `if`-grenarna). Om ett verb eller en ångra-etikett klistras direkt före ett objektnamn (*"Ändra längd på "* + `{objekt}`), formulera strängen så att ordföljden fungerar på svenska. Om samma nyckel delas mellan två vyer (t.ex. `cash` i både balansräkning och kassabok), välj en neutral svensk term (*"Kontant"*) som fungerar på båda ställena.
- **Verifiera faktiskt ICU-stöd innan du kopierar ICU-syntax:** Bara för att `en.json` råkar innehålla `{count, plural, one {...} other {...}}` betyder det inte säkert att appens i18n-bibliotek har laddat en ICU-parser. Sök i källkoden efter `i18next-icu` / `IntlMessageFormat` — saknas stöd visas rå ICU-syntax för användaren, och då måste vi antingen välja en opluraliserad svensk formulering (t.ex. *"Tillgängliga inställningar: {{count}}"*) eller anpassa oss till ramverkets faktiska pluralnycklar (`_one`/`_other`).
- **Hitta alla kopplingspunkter utanför huvudfilen:** Grep:a efter `de` / `de-DE` / `de_DE` för att inte missa backend-felkartor (t.ex. `LLM_ERROR_MESSAGES`), Electron-startfönster/boot-strängar, macOS `Info.plist`, Windows/Mac-teckensnitts-ID:n (`0x041d` / `5`), e2e-regexar, datum-/tidsformat och språkdetektorer i e-post-/citatparsrar (t.ex. svenska `"bifogas"` utöver `"bifogad"`/`"bifogat"`).
- **Unicode-skiftlägesokänslighet för `Å`/`Ä`/`Ö`:** När vi lägger till svenska nyckelord i parsers/matchare (t.ex. Rust/Go/JS), använd **aldrig** ASCII-only `eq_ignore_ascii_case` — använd Unicode-medveten skiftlägesjämförelse (`to_lowercase()` / `casefold()`) så att `"Ämne:"`, `"Återställ"` och `"Överför"` matchar korrekt.
- **Lägg inte till `sv` i `VERIFIED_LANGS` / automatiska standardspråkslistor:** Om ett projekt har en separat lista för modersmålsverifierade språk som väljs automatiskt baserat på OS-språk (t.ex. `VERIFIED_LANGS`), låt bli att lägga in `sv` där förrän en mänsklig granskare eller maintainer ber om det.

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
   - `.po`/gettext: `msgfmt --check --check-format sv.po`
   - YAML/JSON/CSV: strikt parser-kontroll + samma indentering/radslut/nyckelordning som projektet använder (minimal, ren diff!).
   - Projektets egna i18n-tester, linter (`eslint`, `prettier`, `cargo fmt --check`, `cargo clippy`, `ruff`), typkontroll och build-kommando (och språkregistrering i t.ex. språklistan/indexfilen så att svenska faktiskt går att välja i UI!).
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
   - **Verifiera bot-fynd mot källkoden:** Automatiska granskningsbotar (CodeRabbit, Sourcery, Codex, GitGuardian) hittar ibland riktiga buggar (t.ex. trasig ICU-syntax, saknad backend-felkarta eller emoji-regler) men producerar också falska larm (t.ex. att GitGuardian flaggar en vanlig översättningsnyckel som `"admin_password": "Administratörens lösenord"`). Verifiera alltid mot källkoden, åtgärda riktiga fel snabbt och förklara falska larm lugnt och kortfattat.
   - **Svara mänskligt och lyhört på review-kommentarer.** Argumentera aldrig med auto-genererade svar; justera hellre snabbt efter maintainerns stil och önskemål.
5. **Om en PR dröjer eller aldrig mergas:**
   - Låt forken/språkpaketet ligga kvar rent under `github.com/Infraverket/<projekt>` med en kort `SVENSKA.md` (på en separat doc-branch eller i ett separat språkpaket-repo, så upstream-PR:ens diff hålls 100 % ren!) som visar hur svenska användare kan använda översättningen manuellt.
6. **Uppdatera Infraverket:**
   - Kryssa i översättningen på programvaruposten i EmDash (status `submitted` + datum + länkar).
   - När PR:en mergats: uppdatera till `merged` + merge-datum, och uppdatera `swedish_interface` när första officiella releasen med svenskan har släppts.
