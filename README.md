# Infraverkets översättningsinitiativ

Det här arkivet är metodhandboken och navet för **Infraverkets** långsiktiga initiativ för att översätta etablerad öppen källkod till naturlig, korrekt svenska.

- **Publik översikt på webben:** [infraverket.eu/oversattningar/](https://infraverket.eu/oversattningar/)
- **Programvarukatalogen:** [infraverket.eu/programvara/](https://infraverket.eu/programvara/)
- **Ansvarig:** Claes Norin, Norin Media AB (`info@infraverket.eu`)

## Varför gör vi detta?

Bra öppen källkod används över hela världen, men för många svenska företag, organisationer, kommuner och hemmalabb är ett engelskt gränssnitt en onödig tröskel. I stället för att bygga nya program från scratch vill vi stärka etablerade open source-projekt — en noggrant gjord svensk översättning i taget.

AI gör det i dag möjligt att översätta programvara snabbare än förr, men **omedveten maskinöversättning utan kontext ger usla resultat** (som när *stock* i en e-handelsbutik blir *"aktie"* i stället för *"lager"*). Därför bygger allt vårt arbete på en fast, dokumenterad metod.

## Innehåll i det här arkivet

| Dokument | Vad det innehåller |
|---|---|
| [`METOD.md`](METOD.md) | Hela 6-stegsprocessen: urval, förkontroll, kontextanalys, AI-utkast med ordlista, granskningspass, teknisk validering och PR-etikett. |
| [`ORDLISTA.md`](ORDLISTA.md) | Vår gemensamma svenska IT- och gränssnittsordlista — inklusive **falska vänner och domänberoende ord** samt vad som *inte* ska översättas. |
| [`CHECKLISTA.md`](CHECKLISTA.md) | Obligatorisk checklista som bockas av innan någon PR skickas in eller språkpaket publiceras. |
| [`PR-MALL.md`](PR-MALL.md) | Mall för engelska Pull Requests till upstream + mall för `SVENSKA.md` (manuell installation om en PR dröjer eller aldrig mergas). |
| [`scripts/validate_i18n.py`](scripts/validate_i18n.py) | Automatiskt Python-skript som kontrollerar nyckeltäckning, platshållare, HTML/Markdown-taggar, ICU-syntax, förbjudet genitiv-`-s` på varumärken (`--brand`), opluraliserade räknare och stränglängder i JSON-språkfiler. |

## Grundprinciper

1. **Kvalitet före tempo.** Hellre några få riktigt bra, välmående översättningar än dussintals hafsiga.
2. **Respektera projektens arbetssätt.** Använder ett projekt Weblate eller Crowdin, eller avböjer AI-assisterade PR:er i `CONTRIBUTING.md`/`AGENTS.md`, respekterar vi det.
3. **Kontext före översättning.** Inga isolerade ordlistor i blindo — tvetydiga strängar kollas alltid mot källkod och domän.
4. **Full transparens.** Vi redovisar öppet i varje PR att AI har använts som arbetsredskap tillsammans med vår ordlista, kontextgranskning och teknisk validering.
5. **Ingen reklam i gränssnittet.** Aldrig reklamspråk i programmens UI-strängar; eventuell attribution hör hemma i PR-beskrivningen, `SVENSKA.md` eller språkfilens metadata-header där formatet stöder det.

## Översättningsindex

Den fullständiga och filtrerbara katalogen uppdateras löpande på [infraverket.eu/oversattningar/](https://infraverket.eu/oversattningar/).

| Programvara | Katalogsida | Status | Inskickad | Mergad | Repo / PR |
|---|---|---|---|---|---|
| **Hermes Agent** | [infraverket.eu/programvara/hermes-agent/](https://infraverket.eu/programvara/hermes-agent/) | Mergad upstream | 2026-12-09 | 2026-12-11 | [Norin-Media/hermes-lang-sv](https://github.com/Norin-Media/hermes-lang-sv) · [PR #167029](https://github.com/NousResearch/hermes-agent/pull/167029) |
| **Open Notebook** | [infraverket.eu/programvara/open-notebook/](https://infraverket.eu/programvara/open-notebook/) | PR inskickad | 2026-12-18 | — | [Infraverket/open-notebook](https://github.com/Infraverket/open-notebook/tree/feat/i18n-sv-SE) · [PR #1752](https://github.com/lfnovo/open-notebook/pull/1752) |
| **Blinko** | [infraverket.eu/programvara/blinko/](https://infraverket.eu/programvara/blinko/) | PR inskickad | 2026-12-18 | — | [Infraverket/blinko](https://github.com/Infraverket/blinko/tree/i18n-sv) · [PR #1308](https://github.com/blinkospace/blinko/pull/1308) |
| **Krayin CRM** | [infraverket.eu/programvara/krayin-crm/](https://infraverket.eu/programvara/krayin-crm/) | PR inskickad | 2026-12-18 | — | [Infraverket/laravel-crm](https://github.com/Infraverket/laravel-crm/tree/feat/i18n-sv) · [PR #2835](https://github.com/krayin/laravel-crm/pull/2835) |
| **Backrest** | [infraverket.eu/programvara/backrest/](https://infraverket.eu/programvara/backrest/) | PR inskickad | 2026-12-18 | — | [Infraverket/backrest](https://github.com/Infraverket/backrest/tree/feat/i18n-sv) · [PR #1522](https://github.com/garethgeorge/backrest/pull/1522) |
| **RAGFlow** | [infraverket.eu/programvara/ragflow/](https://infraverket.eu/programvara/ragflow/) | PR inskickad | 2026-12-18 | — | [Infraverket/ragflow](https://github.com/Infraverket/ragflow/tree/feat/i18n-sv) · [PR #23872](https://github.com/infiniflow/ragflow/pull/23872) |
| **ChartDB** | [infraverket.eu/programvara/chartdb/](https://infraverket.eu/programvara/chartdb/) | PR inskickad | 2026-12-18 | — | [Infraverket/chartdb](https://github.com/Infraverket/chartdb/tree/feat/i18n-sv) · [PR #1197](https://github.com/chartdb/chartdb/pull/1197) |
| **Dozzle** | [infraverket.eu/programvara/dozzle/](https://infraverket.eu/programvara/dozzle/) | Mergad upstream | 2026-12-18 | 2026-12-18 | [Infraverket/dozzle](https://github.com/Infraverket/dozzle/tree/feat/i18n-sv) · [PR #5845](https://github.com/amir20/dozzle/pull/5845) |
| **ezBookkeeping** | [infraverket.eu/programvara/ezbookkeeping/](https://infraverket.eu/programvara/ezbookkeeping/) | Mergad upstream | 2026-12-18 | 2026-12-18 | [Infraverket/ezbookkeeping](https://github.com/Infraverket/ezbookkeeping/tree/feat/i18n-sv) · [PR #811](https://github.com/mayswind/ezbookkeeping/pull/811) |
| **Leantime** | [infraverket.eu/programvara/leantime/](https://infraverket.eu/programvara/leantime/) | PR inskickad | 2026-12-18 | — | [Infraverket/leantime](https://github.com/Infraverket/leantime/tree/feature/i18n-sv-complete) · [PR #4287](https://github.com/Leantime/leantime/pull/4287) |
| **ChiefOnboarding** | [infraverket.eu/programvara/chiefonboarding/](https://infraverket.eu/programvara/chiefonboarding/) | PR inskickad | 2026-12-18 | — | [Infraverket/ChiefOnboarding](https://github.com/Infraverket/ChiefOnboarding/tree/feat/i18n-sv) · [PR #698](https://github.com/chiefonboarding/ChiefOnboarding/pull/698) |
| **OpenClockwork** | [infraverket.eu/programvara/openclockwork/](https://infraverket.eu/programvara/openclockwork/) | Publik fork + issue | 2026-12-18 | — | [Infraverket/openclockwork](https://github.com/Infraverket/openclockwork/tree/feat/i18n-sv) · [Issue #94](https://github.com/patrickschiller/openclockwork/issues/94) |
| **HeyForm** | [infraverket.eu/programvara/heyform/](https://infraverket.eu/programvara/heyform/) | PR inskickad | 2026-12-18 | — | [Infraverket/heyform](https://github.com/Infraverket/heyform/tree/feat/i18n-sv) · [PR #486](https://github.com/heyform/heyform/pull/486) |
| **Upscayl** | [infraverket.eu/programvara/upscayl/](https://infraverket.eu/programvara/upscayl/) | PR inskickad | 2026-12-18 | — | [Infraverket/upscayl](https://github.com/Infraverket/upscayl/tree/feat/i18n-sv) · [PR #1565](https://github.com/upscayl/upscayl/pull/1565) |
| **Kerberos Agent** | [infraverket.eu/programvara/kerberos-agent/](https://infraverket.eu/programvara/kerberos-agent/) | PR inskickad | 2026-12-18 | — | [Infraverket/agent](https://github.com/Infraverket/agent/tree/feat/i18n-sv) · [PR #391](https://github.com/kerberos-io/agent/pull/391) |
| **Probo** | [infraverket.eu/programvara/probo/](https://infraverket.eu/programvara/probo/) | PR inskickad | 2026-12-18 | — | [Infraverket/probo](https://github.com/Infraverket/probo/tree/feat/i18n-sv) · [PR #2670](https://github.com/getprobo/probo/pull/2670) |
| **Xpra** | [infraverket.eu/programvara/xpra/](https://infraverket.eu/programvara/xpra/) | Mergad upstream | 2026-12-18 | 2026-12-18 | [Infraverket/xpra](https://github.com/Infraverket/xpra/tree/feat/i18n-sv) · [PR #5226](https://github.com/Xpra-org/xpra/pull/5226) |
| **Alexandrie** | [infraverket.eu/programvara/alexandrie/](https://infraverket.eu/programvara/alexandrie/) | PR inskickad | 2026-12-18 | — | [Infraverket/Alexandrie](https://github.com/Infraverket/Alexandrie/tree/feat/i18n-sv) · [PR #844](https://github.com/Smaug6739/Alexandrie/pull/844) |
| **Spliit** | [infraverket.eu/programvara/spliit/](https://infraverket.eu/programvara/spliit/) | PR inskickad | 2026-12-18 | — | [Infraverket/spliit](https://github.com/Infraverket/spliit/tree/feat/i18n-sv-complete) · [PR #729](https://github.com/spliit-app/spliit/pull/729) |
| **WGDashboard** | [infraverket.eu/programvara/wgdashboard/](https://infraverket.eu/programvara/wgdashboard/) | PR inskickad | 2026-12-18 | — | [Infraverket/WGDashboard](https://github.com/Infraverket/WGDashboard/tree/feat/i18n-sv-complete) · [PR #1435](https://github.com/WGDashboard/WGDashboard/pull/1435) |
| **geOrchestra** | [infraverket.eu/programvara/georchestra/](https://infraverket.eu/programvara/georchestra/) | PR inskickad | 2026-12-18 | — | [Infraverket/georchestra](https://github.com/Infraverket/georchestra/tree/feat/i18n-sv) · [PR #4711](https://github.com/georchestra/georchestra/pull/4711) |
| **Padloc** | [infraverket.eu/programvara/padloc/](https://infraverket.eu/programvara/padloc/) | PR inskickad | 2026-12-18 | — | [Infraverket/padloc](https://github.com/Infraverket/padloc/tree/feature/i18n-sv) · [PR #859](https://github.com/padloc/padloc/pull/859) |
| **EtherCalc** | [infraverket.eu/programvara/ethercalc/](https://infraverket.eu/programvara/ethercalc/) | PR inskickad | 2026-12-18 | — | [Infraverket/ethercalc](https://github.com/Infraverket/ethercalc/tree/feat/i18n-sv) · [PR #887](https://github.com/audreyt/ethercalc/pull/887) |
| **GoAccess** | [infraverket.eu/programvara/goaccess/](https://infraverket.eu/programvara/goaccess/) | PR inskickad | 2026-12-18 | — | [Infraverket/goaccess](https://github.com/Infraverket/goaccess/tree/feat/i18n-sv-complete) · [PR #3010](https://github.com/allinurl/goaccess/pull/3010) |
| **Admidio** | [infraverket.eu/programvara/admidio/](https://infraverket.eu/programvara/admidio/) | PR inskickad | 2026-12-18 | — | [Infraverket/admidio](https://github.com/Infraverket/admidio/tree/feat/i18n-sv-complete) · [PR #2447](https://github.com/Admidio/admidio/pull/2447) |
| **Lazydocker** | [infraverket.eu/programvara/lazydocker/](https://infraverket.eu/programvara/lazydocker/) | PR inskickad | 2026-12-18 | — | [Infraverket/lazydocker](https://github.com/Infraverket/lazydocker/tree/feat/i18n-sv) · [PR #872](https://github.com/jesseduffield/lazydocker/pull/872) |
| **Cypht** | [infraverket.eu/programvara/cypht/](https://infraverket.eu/programvara/cypht/) | PR inskickad | 2026-12-18 | — | [Infraverket/cypht](https://github.com/Infraverket/cypht/tree/feat/i18n-sv) · [PR #2187](https://github.com/cypht-org/cypht/pull/2187) |
| **Mailcow** | [infraverket.eu/programvara/mailcow/](https://infraverket.eu/programvara/mailcow/) | PR inskickad | 2026-12-18 | — | [Infraverket/mailcow-dockerized](https://github.com/Infraverket/mailcow-dockerized/tree/feat/i18n-sv-complete) · [PR #7808](https://github.com/mailcow/mailcow-dockerized/pull/7808) |
| **Deming** | [infraverket.eu/programvara/deming/](https://infraverket.eu/programvara/deming/) | Stängd upstream (publik fork) | 2026-12-18 | — | [Infraverket/deming](https://github.com/Infraverket/deming/tree/feat/i18n-sv) · [PR #795](https://github.com/sourcentis/deming/pull/795) |
| **Mailspring** | [infraverket.eu/programvara/mailspring/](https://infraverket.eu/programvara/mailspring/) | Mergad upstream | 2026-12-18 | 2026-12-18 | [Infraverket/Mailspring](https://github.com/Infraverket/Mailspring/tree/feat/i18n-sv-complete) · [PR #3191](https://github.com/Foundry376/Mailspring/pull/3191) |
| **changedetection.io** | [infraverket.eu/programvara/changedetection-io/](https://infraverket.eu/programvara/changedetection-io/) | Mergad upstream | 2026-12-18 | 2026-12-18 | [Infraverket/changedetection.io](https://github.com/Infraverket/changedetection.io/tree/feat/i18n-sv) · [PR #5014](https://github.com/dgtlmoon/changedetection.io/pull/5014) |
| **DbGate** | [infraverket.eu/programvara/dbgate/](https://infraverket.eu/programvara/dbgate/) | PR inskickad | 2026-12-18 | — | [Infraverket/dbgate](https://github.com/Infraverket/dbgate/tree/feat/i18n-sv) · [PR #1673](https://github.com/dbgate/dbgate/pull/1673) |
| **ZoneMinder** | [infraverket.eu/programvara/zoneminder/](https://infraverket.eu/programvara/zoneminder/) | PR inskickad | 2026-12-18 | — | [Infraverket/zoneminder](https://github.com/Infraverket/zoneminder/tree/feat/i18n-sv) · [PR #9150](https://github.com/ZoneMinder/zoneminder/pull/9150) |
| **MapStore** | [infraverket.eu/programvara/mapstore/](https://infraverket.eu/programvara/mapstore/) | PR inskickad | 2026-12-18 | — | [Infraverket/MapStore2](https://github.com/Infraverket/MapStore2/tree/feat/i18n-sv-complete) · [PR #13359](https://github.com/geosolutions-it/MapStore2/pull/13359) |
| **NeoMutt** | [infraverket.eu/programvara/neomutt/](https://infraverket.eu/programvara/neomutt/) | PR inskickad | 2026-12-18 | — | [Infraverket/neomutt](https://github.com/Infraverket/neomutt/tree/feat/i18n-sv-complete) · [PR #5109](https://github.com/neomutt/neomutt/pull/5109) |
| **Jan** | [infraverket.eu/programvara/jan/](https://infraverket.eu/programvara/jan/) | PR inskickad | 2026-12-18 | — | [Infraverket/jan](https://github.com/Infraverket/jan/tree/feat/i18n-sv) · [PR #9833](https://github.com/janhq/jan/pull/9833) |
| **NextCRM** | [infraverket.eu/programvara/nextcrm/](https://infraverket.eu/programvara/nextcrm/) | PR inskickad | 2026-12-18 | — | [Infraverket/nextcrm-app](https://github.com/Infraverket/nextcrm-app/tree/feat/i18n-sv) · [PR #638](https://github.com/pdovhomilja/nextcrm-app/pull/638) |
| **Clawith** | [infraverket.eu/programvara/clawith/](https://infraverket.eu/programvara/clawith/) | PR inskickad | 2026-12-18 | — | [Infraverket/Clawith](https://github.com/Infraverket/Clawith/tree/feat/i18n-sv) · [PR #1041](https://github.com/dataelement/Clawith/pull/1041) |
| **Kestra** | [infraverket.eu/programvara/kestra/](https://infraverket.eu/programvara/kestra/) | PR inskickad | 2026-12-18 | — | [Infraverket/kestra](https://github.com/Infraverket/kestra/tree/feat/i18n-sv) · [PR #24028](https://github.com/kestra-io/kestra/pull/24028) |
| **ebook2audiobook** | [infraverket.eu/programvara/ebook2audiobook/](https://infraverket.eu/programvara/ebook2audiobook/) | Mergad upstream | 2026-12-18 | 2026-12-18 | [Infraverket/ebook2audiobook](https://github.com/Infraverket/ebook2audiobook/tree/feat/i18n-sv) · [PR #2323](https://github.com/DrewThomasson/ebook2audiobook/pull/2323) |
| **Nginx UI** | [infraverket.eu/programvara/nginx-ui/](https://infraverket.eu/programvara/nginx-ui/) | PR inskickad | 2026-12-18 | — | [Infraverket/nginx-ui](https://github.com/Infraverket/nginx-ui/tree/feat/i18n-sv) · [PR #2256](https://github.com/0xJacky/nginx-ui/pull/2256) |
| **Checkmate** | [infraverket.eu/programvara/checkmate/](https://infraverket.eu/programvara/checkmate/) | PR inskickad | 2026-12-18 | — | [Infraverket/Checkmate](https://github.com/Infraverket/Checkmate/tree/feat/i18n-sv) · [PR #4411](https://github.com/bluewave-labs/Checkmate/pull/4411) |
| **Relaticle** | [infraverket.eu/programvara/relaticle/](https://infraverket.eu/programvara/relaticle/) | PR inskickad | 2026-12-18 | — | [Infraverket/relaticle](https://github.com/Infraverket/relaticle/tree/feat/i18n-sv) · [PR #1421](https://github.com/relaticle/relaticle/pull/1421) |
| **Plane** | [infraverket.eu/programvara/plane/](https://infraverket.eu/programvara/plane/) | PR inskickad | 2026-12-18 | — | [Infraverket/plane](https://github.com/Infraverket/plane/tree/feat/i18n-sv) · [PR #10732](https://github.com/makeplane/plane/pull/10732) |
| **BunkerWeb** | [infraverket.eu/programvara/bunkerweb/](https://infraverket.eu/programvara/bunkerweb/) | PR inskickad | 2026-12-18 | — | [Infraverket/bunkerweb](https://github.com/Infraverket/bunkerweb/tree/feat/i18n-sv) · [PR #4318](https://github.com/bunkerity/bunkerweb/pull/4318) |
| **Mailu** | [infraverket.eu/programvara/mailu/](https://infraverket.eu/programvara/mailu/) | PR inskickad | 2026-12-18 | — | [Infraverket/Mailu](https://github.com/Infraverket/Mailu/tree/feat/i18n-sv-complete) · [PR #4297](https://github.com/Mailu/Mailu/pull/4297) |
| **Bigcapital** | [infraverket.eu/programvara/bigcapital/](https://infraverket.eu/programvara/bigcapital/) | PR inskickad | 2026-12-18 | — | [Infraverket/bigcapital](https://github.com/Infraverket/bigcapital/tree/feat/i18n-sv-complete) · [PR #2027](https://github.com/bigcapitalhq/bigcapital/pull/2027) |
| **RosarioSIS** | [infraverket.eu/programvara/rosariosis/](https://infraverket.eu/programvara/rosariosis/) | PR inskickad | 2026-12-18 | — | [Infraverket/rosariosis](https://github.com/Infraverket/rosariosis/tree/feat/i18n-sv-complete) · [PR #308](https://github.com/francoisjacquet/rosariosis/pull/308) |
| **AstrBot** | [infraverket.eu/programvara/astrbot/](https://infraverket.eu/programvara/astrbot/) | PR inskickad | 2026-12-18 | — | [Infraverket/AstrBot](https://github.com/Infraverket/AstrBot/tree/feat/i18n-sv) · [PR #12027](https://github.com/AstrBotDevs/AstrBot/pull/12027) |
| **IceHrm** | [infraverket.eu/programvara/icehrm/](https://infraverket.eu/programvara/icehrm/) | PR inskickad | 2026-12-18 | — | [Infraverket/icehrm](https://github.com/Infraverket/icehrm/tree/feat/i18n-sv-complete) · [PR #432](https://github.com/gamonoid/icehrm/pull/432) |
| **Geotrek-admin** | [infraverket.eu/programvara/geotrek-admin/](https://infraverket.eu/programvara/geotrek-admin/) | PR inskickad | 2026-12-18 | — | [Infraverket/Geotrek-admin](https://github.com/Infraverket/Geotrek-admin/tree/feat/i18n-sv) · [PR #6046](https://github.com/GeotrekCE/Geotrek-admin/pull/6046) |
| **SiYuan** | [infraverket.eu/programvara/siyuan/](https://infraverket.eu/programvara/siyuan/) | PR inskickad | 2026-12-18 | — | [Infraverket/siyuan](https://github.com/Infraverket/siyuan/tree/feat/i18n-sv) · [PR #22153](https://github.com/siyuan-note/siyuan/pull/22153) |
| **MailCraft** | [infraverket.eu/programvara/mailcraft/](https://infraverket.eu/programvara/mailcraft/) | PR inskickad | 2026-12-18 | — | [Infraverket/mailcraft](https://github.com/Infraverket/mailcraft/tree/feat/i18n-sv) · [PR #554](https://github.com/ZIDAN44/mailcraft/pull/554) |
| **Craft Anything** | [infraverket.eu/programvara/craft-anything/](https://infraverket.eu/programvara/craft-anything/) | PR inskickad | 2026-12-19 | — | [Infraverket/craft-anything](https://github.com/Infraverket/craft-anything/tree/feat/i18n-sv) · [PR #3095](https://github.com/storytold/craft-anything/pull/3095) |
| **EffectCraft** | [infraverket.eu/programvara/effectcraft/](https://infraverket.eu/programvara/effectcraft/) | PR inskickad | 2026-12-19 | — | [Infraverket/craft-i18n](https://github.com/Infraverket/craft-i18n/tree/feat/i18n-sv-effectcraft) · [PR #860](https://github.com/storytold/craft-i18n/pull/860) |
| **SoundCraft** | [infraverket.eu/programvara/soundcraft/](https://infraverket.eu/programvara/soundcraft/) | PR inskickad | 2026-12-19 | — | [Infraverket/craft-i18n](https://github.com/Infraverket/craft-i18n/tree/feat/i18n-sv-soundcraft) · [PR #862](https://github.com/storytold/craft-i18n/pull/862) |
| **MaterialCraft** | [infraverket.eu/programvara/materialcraft/](https://infraverket.eu/programvara/materialcraft/) | PR inskickad | 2026-12-19 | — | [Infraverket/materialcraft](https://github.com/Infraverket/materialcraft/tree/feat/i18n-sv) · [PR #527](https://github.com/storytold/materialcraft/pull/527) |
| **FontCraft** | — | PR inskickad | 2026-12-19 | — | [Infraverket/craft-i18n](https://github.com/Infraverket/craft-i18n/tree/feat/i18n-sv-fontcraft) · [PR #861](https://github.com/storytold/craft-i18n/pull/861) |

---

## English note for maintainers

This repository documents the methodology, Swedish terminology glossary, QA checklist, and automated validation tooling used by [Infraverket](https://infraverket.eu/oversattningar/) (maintained by Claes Norin / Norin Media AB) when contributing Swedish (`sv` / `sv-SE`) localizations to open-source software. Suggestions, corrections, or translation requests are welcome via GitHub Issues or `info@infraverket.eu`.
