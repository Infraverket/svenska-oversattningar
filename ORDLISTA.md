# Svensk IT- och programvaruordlista (Infraverket)

Den här ordlistan är vår gemensamma referens för svenska översättningar av öppen källkod. Syftet är **konsekvens** och **naturlig teknisk svenska** — baserad på Svenska datatermgruppens rekommendationer (Rikstermbanken), Svenska GNOME/KDE/`tp-sv`, Microsofts svenska stilguide och Språkrådets *Svenska skrivregler*.

Om ett enskilt projekt redan har en etablerad svensk ordlista eller starkt avvikande domänbegrepp följer vi projektets interna konsekvens, men avvikelser dokumenteras i projektets översättningsanteckningar.

---

## 1. Falska vänner & domänberoende ord (VARNINGSLISTA)

Det är här maskinöversättningar oftast går snett. **Slå alltid upp sammanhanget i källkoden** när du stöter på dessa ord:

| Engelska | Vanligt AI-fel | Rätt översättning (beroende på sammanhang) |
|---|---|---|
| **Stock** | *Aktie* | **Lager / Lagersaldo / I lager** (e-handel, ERP, inventarier). *Aktie* enbart i finans-/börsprogram! |
| **Issue** | *Problem* (överallt) | **Ärende** (ärendehantering, GitHub/Forgejo, support). *Problem* bara vid felbeskrivning. *Utgåva* i publicering. |
| **Save** | *Rädda* | **Spara** (data/inställningar). |
| **Clear** | *Klar / Tydlig* | **Rensa** (knapp: *Rensa filter*, *Rensa cache*), **Tydlig** (adjektiv). |
| **Match** | *Match* (sport) | **Träff / Matchning** (sökning/regex), **Matcha** (verb). |
| **Submit** | *Underkasta / Skicka in* | **Skicka** (formulär) eller mer specifikt (*Spara*, *Publicera*, *Skapa*). |
| **Dismiss** | *Avskeda* | **Stäng / Avfärda** (notis, banner, varning). |
| **Discard** | *Kassera* (ibland klumpigt) | **Förkasta** (*Förkasta ändringar*) eller **Släng** (utkast). |
| **Commit** | *Begå / Förbinda sig* | **Commit** (i Git-verktyg) eller **Verkställ / Spara** (i databastransaktion). |
| **Branch** | *Filial / Bransch* | **Gren** (eller **Branch** i utvecklarverktyg där Git-termer hålls konsekventa). |
| **Pull / Push** | *Dra / Tryck* | **Hämta (pull) / Skicka (push)** i Git/Docker — anpassa till hur teknisk målgruppen är. |
| **Mount** | *Berg / Montera upp* | **Montera** (filsystem, volym i Linux/Docker). |
| **Host** | *Värd* (ibland otydligt) | **Värd / Värdnamn / Server** (nätverk), **Drifta / Hosta** (verb). |
| **Instance** | *Fall / Exempel* | **Instans** (serverinstans, applikationsinstans). |
| **Directory** | *Register* (ibland) | **Katalog** (filsystem, LDAP/användarkatalog). |
| **Folder** | *Katalog* (ibland) | **Mapp** (GUI/filhanterare/e-post). |
| **Library** | *Bibliotek* | **Bibliotek** (kodbibliotek eller mediabibliotek). |
| **Feed** | *Mata / Foder* | **Flöde** (RSS-flöde, aktivitetsflöde). |
| **Thread** | *Tråd* | **Tråd** (diskussionstråd, CPU-tråd). |
| **Seat** | *Säte / Stol* | **Användarplats / Licens** (i SaaS/team-licensiering). |
| **Billing** | *Fakturor* | **Fakturering**. |
| **Invoice** | *Kvitto* | **Faktura** (*Receipt* = **Kvitto**). |
| **Quote** | *Citat* (i affärssystem!) | **Offert** (i CRM/ERP/fakturering), **Citat** (i chatt/editor/forum). |
| **Lead** | *Bly / Leda* | **Lead / Prospekt** (CRM), **Ingress** (publicering). |
| **Order** | *Beställning* vs *Ordning* | **Beställning / Order** (e-handel/ERP), **Ordning / Sorteringsordning** (listor). |
| **Draft** | *Drag / Utkast* | **Utkast** (dokument, e-post, PR). |
| **Pin / Pinned** | *Nål / Stift* | **Fäst / Fäst överst** (inte *nåla*). *PIN* (kod) = **PIN-kod**. |
| **Mute / Muted** | *Stum* | **Tysta / Ljud av** (ljud/samtal) eller **Stäng av aviseringar** (chatt/tråd). |
| **Archive** | *Arkiv* (substantiv) | **Arkivera** (knapp/verb), **Arkiv** (mapp/vy). |
| **Log** | *Timmerstock* | **Logg** (substantiv), **Logga in / Logga ut** (verb). |
| **Run** | *Springa* | **Kör** (knapp/kommando), **Körning** (substantiv: *Senaste körning*). |
| **Trigger** | *Avtryckare* | **Utlösare** (substantiv), **Utlös** (verb). |
| **Bucket** | *Hink* | **Bucket** (S3/objektlagring — behåll engelska facktermen!). |
| **Pool** | *Bassäng* | **Pool** (lagringspool, anslutningspool, arbetarpool). |
| **Rate limit** | *Prisgräns / Hastighetsgräns* | **Anropsgräns / Begränsning av anrop** (API/säkerhet). |
| **Token** | *Pollett / Tecken* | **Token** (API-token, åtkomsttoken, AI-tokens). |
| **Prompt** | *Snabb / Uppmaning* | **Prompt** (AI-sammanhang) eller **Fråga / Uppmaning** (CLI/dialog). |
| **Actually** | *Aktuellt* | **Egentligen / Faktiskt**. |
| **Eventually** | *Eventuellt* | **Så småningom / Till slut**. |
| **Currently** | *Strömvis* | **Just nu / För närvarande**. |
| **Support** | *Stödja* (fel sammanhang) | **Stöd** (tekniskt: *"Stöd för LDAP"*), **Support** (kundsupport). |
| **Invalid** | *Ogiltig / Invalid* | **Ogiltig** (aldrig *invalid* på svenska!). |
| **Deprecated** | *Föråldrad* (ibland vagt) | **Utfasad / Avrådd** (API/inställning som ska tas bort). |
| **Default** | *Standard* | **Standard / Förvald** (t.ex. *Standardvärde*, *Återställ till standard*). |
| **Override** | *Överköra* | **Åsidosätt** (verb), **Åsidosättning** (substantiv). |
| **Fallback** | *Fall tillbaka* | **Reserv / Reservlösning / Reservvärde**. |
| **Toggle** | *Växel* | **Växla** (verb), **Reglage** (UI-komponent). |
| **Checkbox** | *Kryssbox* | **Kryssruta**. |
| **Dropdown** | *Nedrullningsmeny* | **Rullgardinsmeny** (eller bara **Meny**). |
| **Tooltip** | *Verktygstips* | **Verktygstips** eller **Hjälptext**. |
| **Breadcrumb** | *Brödsmula* | **Brödsmulor / Länkstig**. |
| **You're viewing...** | *Du visar...* (betyder *display/show*!) | **Den här sidan visas...** eller **Du tittar på...** (aktivt *visa* på svenska betyder visa upp för någon annan!). |
| **in `{{language}}`** (när platshållaren är egennamn som `English`/`Svenska`) | *på English / på Svenska* | **i språkversionen `{{language}}`** (eller **med språket `{{language}}`**) så att stor bokstav och främmande språknamn flyter naturligt. |
| **Leave / Leaves** (HR-system) | *Löv / Lämna* | **Ledighet / Frånvaro** (*Leaves Per Year* → **Ledighetsdagar per år**, *Leave Management* → **Frånvarohantering**). |
| **Pay grade** (HR/lön) | *Betala betyg* | **Lönegrad / Lönegrupp**. |
| **Head / Heads** (HR/organisation) | *Huvud / Beger sig* | **Chef / Avdelningschefer**. |
| **Cash** (delad nyckel i bank + bokföring) | *Kontantmetoden* (fel i bankkontokolumn!) | **Kontant** (fungerar för både kontantkonto och kontantmetod när samma nyckel används på båda ställena). |
| **On generation / delivery mode** (återkommande faktura) | *Vid förfallodatum* (det är betalningsdatumet!) | **Vid utställande / Vid generering**. |
| **Every `N` years / Repeats every** (kalendrar/återkommande) | *Varje N år* / *Upprepas varje `2 veckor`* | **Vart `N`:e år** (t.ex. `Vart %@:e år`); för etikett framför `2 veckor`/`3 månader`, använd **`Upprepningsintervall`** i stället för *"Upprepas varje"*. Håll även **`Organisatör`** konsekvent i kalendervyer (inte blandat med *Arrangör*). |
| **H and V** (grafik/layout) | *H och V* (betyder *Höger och Vänster* på svenska!) | **Vågrätt och lodrätt** (skriv ut — använd aldrig `H`/`V` för *Horizontal/Vertical* på svenska!). |
| **Drop shadow** (grafik/video) | *Släppskugga* | **Slagskugga**. |
| **Lens** (foto/video/optik) | *Lins* | **Objektiv** (för kamera-/optikeffekter). |
| **Bar / Beat / Meter / Clipping** (ljud/DAW) | *Fält / Slag / Mätare / Urklipp* | **Takt / Slag / Taktart / Klippning** (*Clip* = **Klipp**, *Metering* = **Mätning**, *Fader* = **Regel**, *Pan* = **Panorering**, *Velocity* = **Anslagsstyrka**). |
| **Weight / Light / Black / Scripts** (typografi) | *Tjocklek / Ljust / Svart / Skript* | **Vikt / Mager / Ultrafet / Skriftsystem** (*Oldstyle figures* → **Medievalsiffror**, *Small caps* → **Kapitäler**, *Glyph* → **Glyf**). |
| **Roughness / Coat / Fuzz / Subsurface / Tiling** (3D/PBR) | *Grovhet / Kappa / Ludd* | **Råhet / Lackskikt / Ludd / Underytspridning / Kakling** (*Ambient Occlusion* → **Omgivningsocklusion**, *Normal map* → **Normalkarta**, *Viewport* → **Vyport**). |
| **Bilagepåminnelser (e-post)** | Glömmer passivform | Ta alltid med **`bifogas`** (*"Fakturan bifogas."*) utöver `bifogad`/`bifogat`/`bifogade`/`bifogar`/`bilaga`/`bilagor`. |
| **Due / Due date / Assignment is Due / Not due** (skola vs ekonomi) | *Förfaller / Förfallodatum / Uppgiften har förfallit* (fakturajargong!) | **Sista datum** (fungerar för både skoluppgifter och avgifter och krockar inte med `Submission date` = *Inlämningsdatum*), **Uppgiften ska lämnas in**, **Före sista datum**. |
| **GPA Value / Base Grading Scale** (skola) | *Medelbetygsvärde / Grundbetygsskala* | **Betygsvärde** (enskilt betygs poängvärde, Skolverket), **Oviktat betygsvärde**, **Betygsskalans bas** (numeriskt maxvärde). |
| **Rotation** (skolschema) | *Schematisk rotation* (= diagrammatisk!) | **Schemarotation**. |
| **Time In / Time Out** (besökslogg/skolsköterska) | *Ankomsttid / Avgångstid* (tåg/flyg!) | **Tid in / Tid ut**. |
| **Hide Headers** (brev/utskrifter) | *Dölj rubriker* | **Dölj sidhuvuden**. |
| **Poll completed** (efter lagd röst) | *Omröstning avslutad* (= stängd!) | **Omröstning besvarad**. |
| **Visible Between `[start]` to `[end]`** | *Synlig mellan X till Y* (grammatikfel!) | **Visningsperiod** (eller *mellan X och Y* — aldrig *mellan … till* på svenska). |
| **Negative balance** (betalningsuppmaning) | *Betala in det negativa saldot* | **Betala in underskottet**. |
| **Have missing `[X]`** | *Har saknade närvarouppgifter* (svengelska!) | **Har oregistrerad närvaro** / **Saknar `[X]`**. |
| **Grant access for `[users]`** | *Ge åtkomst för valda elever* | **Ge valda elever åtkomst** (eller *åtkomst till*). |
| **Ungroup by `[X]`** | *Avgruppera per `[X]`* (svengelska!) | **Ta bort gruppering per `[X]`** / **Ta bort familjegruppering**. |
| **Visit the link** | *Besök följande länk* (anglicism!) | **Öppna följande länk** / **Klicka på följande länk**. |
| **Major / Minor / Patch** (semver-val) | Blanda *Huvudversion* med *Minor*/*Patch* | Håll samtliga semver-etiketter konsekventa (`Major`, `Minor`, `Patch`) när syskonsträngar behåller engelska beteckningar. |
| **Cancel / OK / Loading…** | *Annullera* / *OKEJ* / *Lastning…* | **Avbryt** (*Makulerad* enbart för makulerade bokföringsposter/ordrar), **OK**, **Laddar… / Läser in…**. |
| **Body / Headers** (HTTP, API, e-post) | *Kropp / Svarskommitté / Rubriker* | **Innehåll / Meddelandetext** och **Huvuden / Meddelandehuvuden** (*Rubriker* bara för HTML-rubriker H1–H6). |
| **Credentials** | *Referenser* | **Inloggningsuppgifter / Autentiseringsuppgifter**. |
| **Assignee** (ärenden/datastyrning) | *Ägare / Tilldelare* | **Ansvarig / Tilldelad** (kollidera aldrig med *Owner* = **Ägare**!). |
| **Parent / Child / Orphan** (träd, sidor, konton, ontologi) | *Förälder / Barn / Föräldralösa* | **Överordnad / Underordnad** (även *Undersida*, *Underkonto*, *Underordnade*) och **Övergivna** (*övergivna index*). |
| **Broader / Narrower** (SKOS/ordlistor/ontologi) | *Bredare / Smalare* | **Överordnat begrepp / Underordnat begrepp**. |
| **Resolution** (ärenden/incidenter vs skärm) | *Upplösning* | **Lösning** (i ärenden/incidenter); *Upplösning* enbart för skärm/bild/video. |
| **View / View Definition** (SQL-vy) | *Visa definition* | **Vy / Vydefinition**. |
| **Collapse / Expand** (träd/paneler) | *Komprimera / Kollapsa* | **Fäll ihop / Fäll ut**. |
| **Impersonate / Impersonation** (IAM/admin) | *Personifiera / Personifiering* | **Agera som / Identitetsväxling**. |
| **Worksheet** (jämte *Spreadsheet* = *Kalkylblad*) | *Kalkylblad* (kollision!) | **Arbetsblad** (eller *Blad*). |
| **Tangentnamn** (`Return`, `Enter`, `Escape`, `Shift`, `Tab`, `Insert`, `Win`) | *Återgå, Stiga på, Fly, Flytta, Flik, Föra in, Vinna* | Behåll vedertagna tangentnamn: **Retur / Enter, Escape, Skift, Tab, Insert, Win, Mellanslag**. |
| **Running / Not running / Kill process** | *Löpning / Springer inte / Avliva process* | **Körs / Körs inte / Avsluta process** (alt. *Tvinga avslut*). |
| **Pairing / Turn on** (enheter/ström) | *Parning / Sätta på* | **Parkoppling** (*Parkopplingslänk*) / **Slå på** (*Slå av*). |
| **Port / Charge rate / Wrap / System tray / WebSocket** | *Hamn / Debiteringshastighet / Omslag / Systemfack / Webbuttag* | **Port / Laddningshastighet / Radbrytning / Meddelandefält / WebSocket**. |
| **Hyphen vs Slash** (validering/slugs) | Förväxlar `-` och `/` | **Bindestreck** (`-`) vs **Snedstreck** (`/`) — kontrollera regexen i källkoden! |
| **Bokföring & redovisning (ERP)** | *Vinst och förlust / Journalpost / Nuvarande tillgångar / Pengar i handen / Växter och maskiner / Verktygskostnader / Avkastning* | **Resultaträkning** (*Profit & Loss*), **Balansräkning** (*Balance Sheet*), **Råbalans** (*Trial Balance*), **Kontoplan** (*Chart of Accounts*), **Verifikation** (*Journal Entry*), **Kundfordringar / Leverantörsskulder** (*AR/AP*), **Omsättningstillgångar / Kortfristiga skulder** (*Current Assets/Liabilities*), **Debet / Kredit**, **Kreditnota / Debetnota**, **Bokföringsdatum** (*Posting Date*), **Kassa** (*Cash in Hand*), **Anläggningar och maskiner** (*Plants & Machineries*), **El, vatten och värme** (*Utility Expenses*), **Representationskostnader** (*Entertainment Expenses*), **Checkräkningskredit** (*Bank Overdraft*), **Balanserat resultat** (*Retained Earnings*), **Omvänd skattskyldighet** (*Reverse Charge*), **Bortskrivning / Avskrivning** (*Write Off / Depreciation*). |
| **Lager & kassa (POS)** | *Inventeringsinställningar / Materiell fråga / Avkastning / Betalad förändring / Benämning / Post* | **Lagerinställningar** (*Inventory Settings* — *Inventering* betyder lagerräkning!), **Materialuttag / Materialinleverans** (*Material Issue/Receipt*), **Retur** (*Return*), **Utbetald växel** (*Paid Change*), **Valör** (*Denomination*), **Kassa (POS)** (*POS*). |
| **3D-utskrift / Slicer** | Bokstavlig maskinöversättning | **Extruder**, **Munstycke** (*Nozzle*), **Utskriftsbädd** (*Print bed*), **Fyllning** (*Infill*), **Stödstrukturer** (*Supports*), **Skikt** (*Layer*), **Söm** (*Seam*), **Brätte / Kjol / Flotte** (*Brim / Skirt / Raft*). |
| **Vektorgrafik (SVG)** | *Sökvägsverktyg / Linecap: Rumpa / samordna / poäng* | **Banverktyg** (*Path Tool*), **Linjeände: rak / rund / fyrkantig** (*Linecap: Butt / Round / Square*), **Linjehörn: fasat / gerat / runt**, **koordinat** (*coordinate*), **uddar** (*star points*), **Rityta** (*Canvas*), **Fästning** (*Snapping*). |
| **Nätverksövervakning & SNMP** | *Ansökningar / Aktuell / Protokoll / Betygsätt / Kunder / Omröstning / Hamnar / Radie / Grafit / Rökning / Oxiderat* | **Applikationer** (*Applications*), **Ström** (*Current*, A), **Minuter** (*Minutes*, tid), **Hastighet** (*Rate*), **Klienter** (*Clients*), **Pollad / Poller** (*Polled / Poller*), **Portar** (*Ports*), **RADIUS / Graphite / SmokePing / Oxidized** (behåll produkt-/protokollnamn!), **Flyttal** (*Float*, aldrig *flottör*). |
| **Unmute / Type (verb) / Menubar** | *Avaktivera / Typ / Menybräda* | **Slå på aviseringar / Slå på ljud** (*Unmute* — aldrig motsatsen *Avaktivera*!), **Skriv** (*Type :delete*), **Menyrad** (*Menubar*). |
| **Write-only** | *Skrivskyddad* (= *read-only*, motsatsen!) | **Endast skrivbar** (t.ex. privata SAML-nycklar och API-hemligheter). |
| **Speaker / Speakers** | *Högtalare* för talare i transkribering | **Talare** (*Talarigenkänning*, *Talare 1*) när det avser personer i ljud/möten; **Högtalare** enbart för ljudutgångsenhet (kontrollera alltid i källkoden!). |
| **Left / Leftover** | *Vänster* (riktning!) | **Kvar** (*"950 tecken kvar"*). |
| **Play sound** | *Spelljud* ("game sound"!) | **Spela upp ljud**. |
| **Format** (väljare/rubrik) | *Formatera* (verb!) | **Format** (substantiv för export-/filformat; *Formatera* enbart för åtgärd på text eller disk). |
| **Map mode** (fjärrskrivbord) | *Kartläge* | **Mappningsläge** (1:1-tangentmappning). |
| **Tenant / Locale** (SaaS & CMS) | *Hyresgäst / Plats / Lokal* | **Klientorganisation** (*Tenant*) och **Språk / Språkinställning** (*Locale*, *All locales* → **Alla språk**). |
| **Checked / Unchecked / Condition** | *Kontrollerad / Skick* | **Markerad / Omarkerad** (kryssruta) och **Villkor** (regel-/formulärlogik). |
| **File (meny) / Select all / Inspect element** | *Fil / Välj alla / Inspektera del* | **Arkiv** (standard i skrivbordsmenyrad), **Markera allt** (text/redigering), **Inspektera element** (webbläsare/DevTools). |
| **GRC & informationssäkerhet** | *Kompositör / Efterlevande objekt / Säkerhetsråd / Fynd / Behandling / Trets regler* | **Sammanställare** (*Composer*), **Uppfyllda krav** (*Compliant items*), **Säkerhetsmeddelanden** (*Security advisories*), **Tillämpad åtgärd** (*Applied control*), **Avvikelse** (*Finding*), **Riskhantering** (*Risk treatment* — håll isär från GDPR *Processing* = **Behandling**!), **Regula de tri** (*Rule of Three*). |
| **S3 & objektlagring** | Bokstavlig översättning | **Bucket** (behåll), **Objektlås** (*Object Lock*), **Juridisk spärr** (*Legal Hold*), **Kvarhållning** (*Retention*), **Efterlevnad / Styrning** (*Compliance / Governance*), **Livscykelregel** (*Lifecycle rule*), **Avveckling** (*Decommission*), **Förkontroll** (*Preflight*). |
| **Working plan** (bokningssystem) | *Arbetsplanskonfiguration* | **Arbetsschema** (*Schemaavvikelse* för *Exception*). |
| **Belarusian** (språklistor) | *Vitryska* | **Belarusiska** (modern svensk standard). |
| **3D-CAD & mekanik** (*SolidCraft*) | *Webbläsare / Kul / Revben / Plant mönster / Lapp / Rensa / Projekt / Antal* | **Modellträd** (*Browser* i CAD), **Kulled** (*Ball* i mekanik), **Ribba** (*Rib*), **Utbredning** (*Flat Pattern*), **Fyllnadsyta** (*Patch*), **Transparent** (*Clear* i rendering), **Projicerar** (*Projects*, verb!), **Storhet** (*Quantity* i fysikdiagram), **Planförsänkning / Konisk försänkning** (*Counterbore / Countersink*), **Bockning / Fläns / Avrundning / Fasning** (*Bend / Flange / Fillet / Chamfer*). |
| **Investeringar & portfölj** (*Ghostfolio*) | Blanda ihop med e-handel (*Lager*) | **Aktie** (*Stock / Equity* i finansappar — *Lager* gäller e-handel/ERP!), **Innehav** (*Holding*), **Nettoförmögenhet** (*Net worth*), **Tillgångsslag** (*Asset class*), **Utdelning / Direktavkastning** (*Dividend / Yield*), **Jämförelseindex** (*Benchmark*), **Ombalansering** (*Rebalancing*), **Bevakningslista** (*Watchlist*), **Ögonblicksbild av portfölj** (*Portfolio snapshot*). |
| **Containrar, CNCF & DevOps** (*Harbor*, *Semaphore UI*) | *Lager* för Ansible *Inventory*, bokstavlig översättning | **Register** (*Registry*), **Avbildning** (*Image*), **Artifakt** (*Artifact*), **Taggkvarhållning** (*Tag retention*), **Oföränderlighet** (*Immutability*), **Skräpsamling** (*Garbage collection*), **Tillåtelselista** (*Allowlist*), **Inventering** (*Inventory* i Ansible — skilj från e-handelns *Lager*!). |
| **BI & dataanalys** (*Rill*) | *Måtttyp* (trippelkonsonant!) | **Mått** (*Measure*; *Measure type* → **Mätvärdestyp**), **Mätvärdesvy** (*Metrics view*), **Topplista** (*Leaderboard*), **Pivottabell** (*Pivot table*), **Tidsintervall** (*Time range*), **Uppdelning** (*Breakdown*). |
| **Felspårning & AI-agenter** (*GlitchTip*, *ZeroClaw*, *nanobot*) | *Övervakare / Förflutet / Allt klart / Huvud* | **Stackspårning** (*Stack trace*), **Drifttidsövervakare** (*Uptime monitor*), **Hjärtslag** (*Heartbeat*), **Källkarta** (*Source map*), **Löst / Olöst** (*Resolved / Unresolved*), **Processövervakare** (*Supervisor*), **Förfluten tid** (*Elapsed*), **Allt i sin ordning** (*All clear* — inte *Allt klart* = "done"!), **Huvudsession** (*Main session*), **Sandlåda** (*Sandbox*), **Underagent** (*Subagent*). |
| **Bar / Status bar / Input bar / Bar item** (GUI/TUI, t.ex. *WeeChat*) | *List / Lista över lister / Listobjekt / Statuslist* | **Fält / Statusfält / Inmatningsfält / Titelfält / Hjälpfält / Fältobjekt** (eller *Verktygsfält / Menyrad*). Undvik *list* för `bar` — det krockar med *lista* och *listobjekt* tolkas som `<li>`! *(Skilj från DAW/musik ovan där `Bar` = **Takt**.)* |
| **Headless mode** | *Huvudlöst läge* | **Läge utan gränssnitt** (alt. *headless-läge* i strikt utvecklarkontext). |
| **Route** (API/routing) | *Rutten* (= "rotten" på svenska!) | **API-rutt / API-rutten / Sökväg** (undvik fristående bestämd form *rutten*). |
| **IRC & TUI-chatt** (*WeeChat*) | *Du dödades av / Förmågor / CTCP-åtgärd / Fångst* | **Du tvångsfrånkopplades (KILL) av** (*You were killed by*), **Klientfunktioner** (*IRCv3 capabilities* — blanda inte med *förmågor*), **CTCP-handling** (*CTCP action*, matchar `/me` = *Handling*), **Fånga upp / Uppfångning** (*Grab* vid tangentfångst — undvik jakt-/fiskeordet *fångst*), **Rotfält / Fältfönster** (*root bar / bar window*). |
| **Date added / Date updated** | *Datum tillagt / Datum uppdaterat* | **Tilläggsdatum** / **Uppdateringsdatum** (eller *Tillagd* / *Uppdaterad* i hela satser). |
| **Fallback to `[X]`** | *Faller tillbaka på `[X]`* | **Annars används `[X]`** / **Använd `[X]` som reservvärde**. |
| **Missing `[X]`** (felmeddelanden) | *Saknade proxyinställningar* | **`[X]` saknas** (t.ex. **Proxyinställningar saknas**). |
| **is off / if off** (i svensk löptext) | *är off / om off* | **är inaktiverat (off)** / **om inaktiverat (off)** (behåll värdet `off` inom parentes när det är ett konfigurationsvärde). |
| **Fulfillment Notification** (e-handel, t.ex. *Spree*) | *Beställning skickad* (fel vid delleverans/upphämtning!) | **Leveransavisering** (täcker både delleverans, full leverans, upphämtning och digitalt). |
| **Child process / Fill direction / Return code flag / Verbose** | *Barnprocess / Fyllnadsriktning / Returkodflagga / (utförlig)* | **Underprocess**, **Fyllningsriktning**, **Returkodsflagga** (med foge-s!), **(utförligt)** (adverb för `verbose`), **Den `<substantiv>` som körs** (inte klumpigt particip *den körande instansen*). |
| **Larmhantering & driftövervakning** (*Alerta*) | *Strömavbrott / Lägga på hyllan / Bekräfta / Flaxande* | **Larmpaus** (*Blackout*), **Skjut upp / Återaktivera** (*Shelve / Unshelve*), **Kvittera / Ångra kvittering** (*Ack / Unack*), **fladdrande** (*Flapping*), **Korrelerat** (*Correlated*). |
| **Extensions** (fil- och e-boksfilter, t.ex. *Calibre-Web*) | *Tillägg* (krockar med plugins/extensions!) | **Filändelser** (när det avser `.epub`/`.pdf`-formatfilter; *Tillägg* enbart för insticksmoduler/webbläsartillägg). |
| **Username / From Email / Encryption** (äldre maskinöversättningar) | *Smeknamn / Från meddelande / SSL* | **Användarnamn**, **Avsändaradress**, **Kryptering** (skriv aldrig bara *SSL* för generisk *Encryption*). |
| **PaymentIntent** (Stripe/betalningsflöden, t.ex. *OpnForm*) | *Betalningsavsikt* | **starta betalningen / betalningssession** (översätt inte interna API-objektnamn ordagrant i felmeddelanden till slutanvändare). |
| **Worktree** (Git/utvecklarverktyg, t.ex. *OpenCode*) | *Arbetsträd / det nya arbetsytan* | **worktree** (behåll etablerad Git-term, utrum *en worktree*, i stället för konstruerat *arbetsträd*). |
| **Moderation / Loading…** (*Fider*) | *Måtta / Belastning…* | **Moderering** (innehållsmoderering) och **Laddar…** (inte fysisk *belastning*). |
| **Concurrency** (*listmonk*) | *Konkurrens* | **Samtidighet** (samtidiga trådar/arbetare, inte marknadskonkurrens!). |
| **Driver / Claims mapping / Live / Prompt hints** (*Memos*) | *Förare / Skadekartläggning / Bo / Snabba tips* | **Drivrutin** (databas/maskinvara), **Mappning av claims** (OIDC/SSO — *skadekartläggning* är försäkring!), **Live** (inte verbet *bo*!), **Prompttips** (AI-prompt, inte adjektivet *snabb*!). |
| **Property / Key events / Journeys paths** (*Umami*, *Rybbit*) | *Fastighet / Tangentbordshändelser* | **Egenskap** (analyshändelser — aldrig *fastighet*!), **Egendom** (officiell svensk Google Search Console-term: *domänegendom*, *URL-prefixegendom*), **Nyckelhändelser / viktiga interaktioner** (när `Key` ställs mot `All` i sessionsinspelningar), samt **väg / vägar** i användarresor (*Journeys*) till skillnad från URL-**sökväg**. |
| **Cleared Amount / Recorded / Reconciled / Withholding / Pie chart** (*Akaunting*) | *Rensa Antal / spelade in en betalning / förenad / försonat / Kvarhållning / Tårt* | **Avstämt belopp** (*Cleared Amount*), **registrerade en betalning** (*recorded a payment*), **avstämd / avstämda** (*reconciled*), **Källskatt** (*Withholding tax*), **Cirkeldiagram / Cirkel** (*Pie chart*), samt tydlig åtskillnad mellan **Faktura** (*Invoice*) och **Leverantörsfaktura** (*Bill*). |
| **NVR & kameraövervakning** (*MiBee NVR*, *Frigate*, *ZoneMinder*) | *Bo / Underström vs huvudflöde / Vaktrunda* | **Direktvisning** (*Live View*), **Huvudström / Underström** (*Main Stream / Sub Stream*), **Rörelsedetektering / Objektdetektering**, **Detekteringszon**, **Ögonblicksbild** (*Snapshot*), **Omkodning** (*Transcoding*), **Patrullering** (*PTZ Patrol*), **Förval** (*PTZ Preset*), **Tvåvägsljud** (*Two-way audio*). |
| **Browse history** (AI-agentverktyg, *Hivekeep*) | *Webbhistorik* (fel när verktyget söker i chatthistorik!) | **Bläddra i historik** — kontrollera alltid verktygets källkod för att skilja konversationshistorik från webbläsarhistorik. |

---

## 2. Standardiserade gränssnittstermer (UI)

### Knappar och vanliga åtgärder (imperativ)
| Engelska | Svenska |
|---|---|
| Add | Lägg till |
| Apply | Verkställ |
| Back | Tillbaka |
| Cancel | Avbryt |
| Close | Stäng |
| Confirm | Bekräfta |
| Continue | Fortsätt |
| Copy | Kopiera |
| Copy link | Kopiera länk |
| Create | Skapa |
| Delete | Ta bort (alt. *Radera* vid permanent destruktiv åtgärd) |
| Done | Klar |
| Download | Ladda ner |
| Duplicate | Duplicera |
| Edit | Redigera |
| Enable / Disable | Aktivera / Inaktivera |
| Export / Import | Exportera / Importera |
| Filter | Filtrera |
| Hide / Show | Dölj / Visa |
| Install / Uninstall | Installera / Avinstallera |
| Invite | Bjud in |
| Learn more | Läs mer |
| Load more | Visa fler / Ladda fler |
| Log in / Sign in | Logga in |
| Log out / Sign out | Logga ut |
| Manage | Hantera |
| Next / Previous | Nästa / Föregående |
| Open | Öppna |
| Paste | Klistra in |
| Preview | Förhandsgranska |
| Publish / Unpublish | Publicera / Avpublicera |
| Refresh / Reload | Uppdatera / Ladda om |
| Remove | Ta bort |
| Rename | Byt namn |
| Reply | Svara |
| Reset | Återställ |
| Restore | Återställ (från backup/papperskorg) |
| Retry / Try again | Försök igen |
| Revoke | Återkalla |
| Save | Spara |
| Save changes | Spara ändringar |
| Search | Sök |
| Select / Select all | Välj / Markera alla |
| Send | Skicka |
| Share | Dela |
| Sign up / Register | Skapa konto / Registrera dig |
| Skip | Hoppa över |
| Sort | Sortera |
| Start / Stop / Restart | Starta / Stoppa / Starta om |
| Sync / Synchronize | Synkronisera |
| Undo / Redo | Ångra / Gör om |
| Unlink / Disconnect | Koppla bort / Koppla från |
| Update | Uppdatera |
| Upload | Ladda upp |
| View | Visa |

### Navigation, inställningar och struktur
| Engelska | Svenska |
|---|---|
| About | Om |
| Account | Konto |
| Activity | Aktivitet |
| Admin / Administration | Administration (kort: *Admin*) |
| Advanced | Avancerat |
| Appearance | Utseende |
| Audit log | Granskningslogg |
| Authentication | Autentisering |
| Authorization | Auktorisering / Behörighet |
| Backup | Säkerhetskopia / Säkerhetskopiering |
| Billing | Fakturering |
| Bookmarks | Bokmärken |
| Categories | Kategorier |
| Changelog | Ändringslogg |
| Comments | Kommentarer |
| Configuration | Konfiguration |
| Credentials | Inloggningsuppgifter / Autentiseringsuppgifter |
| Dark mode / Light mode | Mörkt läge / Ljust läge (alt. *Mörkt tema / Ljust tema*) |
| Dashboard | Översikt (alt. *Kontrollpanel* i drift-/serververktyg) |
| Documentation | Dokumentation |
| Environment | Miljö |
| Environment variable | Miljövariabel |
| Favorites | Favoriter |
| General | Allmänt |
| Health check | Hälsokontroll |
| Help | Hjälp |
| History | Historik |
| Home | Start (eller *Hem* i konsument-/skrivbordsappar) |
| Inbox | Inkorg |
| Integrations | Integrationer |
| Keyboard shortcuts | Kortkommandon |
| Language | Språk |
| Logs | Loggar |
| Maintenance | Underhåll |
| Members | Medlemmar |
| Notifications | Aviseringar |
| Overview | Översikt |
| Password | Lösenord |
| Permissions | Behörigheter |
| Preferences | Inställningar |
| Privacy | Integritet |
| Profile | Profil |
| Projects | Projekt |
| Queue | Kö |
| Recycle bin / Trash | Papperskorg |
| Role / Roles | Roll / Roller |
| Schedule | Schema / Schemaläggning |
| Security | Säkerhet |
| Self-hosted | Egenhostad / Självhostad (substantiv: *självhosting*) |
| Server | Server |
| Session | Session |
| Settings | Inställningar |
| Status | Status |
| Storage | Lagring |
| Summary | Sammanfattning |
| System | System |
| Tags | Taggar (alt. *Etiketter* i ärende-/e-postsystem) |
| Team | Team |
| Template | Mall |
| Theme | Tema |
| Time zone | Tidszon |
| Two-factor authentication (2FA) | Tvåfaktorsautentisering (2FA) |
| Updates | Uppdateringar |
| Usage | Användning |
| User / Users | Användare |
| Username | Användarnamn |
| Version | Version |
| Visibility | Synlighet |
| Workspace | Arbetsyta |

### Tillstånd och återkoppling
| Engelska | Svenska |
|---|---|
| Active / Inactive | Aktiv / Inaktiv |
| Available / Unavailable | Tillgänglig / Otillgänglig |
| Connected / Disconnected | Ansluten / Frånkopplad |
| Copied! | Kopierad! / Kopierat! |
| Enabled / Disabled | Aktiverad / Inaktiverad |
| Error | Fel |
| Failed | Misslyckades |
| In progress | Pågår |
| Info | Information |
| Loading… | Laddar… |
| Offline / Online | Offline / Online |
| Pending | Väntar / Väntande |
| Required | Obligatoriskt |
| Optional | Valfritt |
| Saved | Sparat / Sparad |
| Saving… | Sparar… |
| Success | Klart / Lyckades |
| Unknown | Okänd / Okänt |
| Unsaved changes | Osparade ändringar |
| Verified / Unverified | Verifierad / Ej verifierad |
| Warning | Varning |

---

## 3. Facktermer som normalt BEHÅLLS på engelska (eller försvenskas varsamt)

Tvinga inte fram konstlade svenska nyord när IT-branschen i Sverige använder standardtermen:

- **Protokoll, standarder och akronymer:** `API`, `CLI`, `MCP`, `REST`, `GraphQL`, `gRPC`, `SSH`, `TLS`, `SSL`, `DNS`, `DHCP`, `VPN`, `HTTP`, `HTTPS`, `SMTP`, `IMAP`, `LDAP`, `OIDC`, `OAuth`, `SAML`, `SSO`, `JSON`, `YAML`, `XML`, `CSV`, `SQL`, `URL`, `URI`, `IP`, `UUID`, `JWT`, `RBAC`, `CORS`, `CI/CD`.
- **Tekniska begrepp i infrastruktur och utveckling:** `Docker`, `container` (pl. *containrar*), `Kubernetes`, `Pod`, `Webhook` (pl. *webhooks*), `Cron` / `cron-jobb`, `Cache` (*cacha*, *cacheminne*), `Proxy`, `Reverse proxy` (*omvänd proxy*), `Token` (*API-token*), `Slug`, `Markdown`, `Regex` (*reguljärt uttryck* i nybörjarvänliga appar), `Pull Request` (i Git-verktyg), `Repository` (*kodarkiv* i allmänna texter, *repo/repository* i Git-verktyg), `Bucket` (S3), `Prompt` (AI), `LLM`, `Plugin` (*tillägg* i slutanvändarappar, *plugin* i tekniska verktyg).
- **Egennamn och produktnamn:** Översätt, ändra eller böj **aldrig** varumärken eller produktnamn — lägg inte heller på svenskt genitiv-`-s`!
  - Fel: *"Open Notebooks API-server"*, *"Doclings standardprompt"*, *"GitHubs anropsgränser"*
  - Rätt: *"API-servern för Open Notebook"*, *"standardprompten i Docling"*, *"anropsgränserna hos GitHub"*
  - Vid sammansättning: bindestreck med oförändrat grundnamn (`GitHub-arkiv`, `Docker-behållare`).

---

## 4. Svenska språkregler i gränssnitt

1. **Sentence case (stor bokstav bara i början av meningen):**
   - Rätt: `Skapa ny säkerhetskopia`
   - Fel: `Skapa Ny Säkerhetskopia`
2. **Sammanskrivningar (aldrig särskrivning eller trippelkonsonant):**
   - Rätt: `användarnamn`, `åtkomstnyckel`, `databasanslutning`, `webbläsarflik`, `säkerhetskopiering`
   - Med engelsk förled eller akronym används bindestreck enligt Språkrådet: `API-nyckel`, `SSH-nyckel`, `Docker-behållare`, `OAuth-leverantör`, `e-postadress`, `2FA-kod`.
   - **Inga trippelkonsonanter:** Svenskan tillåter aldrig tre likadana konsonanter i rad — skriv `fjärr-register` (inte *fjärrregister*) eller omformulera (`Mätvärdestyp` i stället för *Måtttyp*, `Typ av etikett` i stället för *Etiketttyp*, `åtkomstskydd` i stället för *tillgångsskydd*).
   - **Aldrig engelskt `-s` klistrat på platshållare:** Skriv aldrig `{{brandName}}s` eller `{{entity}}s` (ger felaktig varumärkesgenitiv eller trasig svensk plural) — omformulera med preposition (*"infrastrukturen för {{brandName}}"*) eller antalsetikett (*"{{count}} objekt ({{entity}})"*).
   - **Inga dubbelpluraler på engelska lånord:** Sätt aldrig svenskt bestämt `-en` ovanpå ett engelskt plural-`-s` (*hooksen*, *tokensen*, *webhooksen*, *pluginsen*) — skriv i stället **`alla hooks`**, **`dessa tokens`** eller försvenskat **`tilläggen`** / **`insticksmodulerna`**.
3. **Datum, tid, ordningstal och tal:**
   - Datum: `YYYY-MM-DD` (ISO 8601) eller `18 dec 2026` / `18 december 2026` (utan dansk/tysk ordningstalspunkt efter datumet!). Månader och veckodagar skrivs med **liten bokstav** på svenska (`januari`–`december`, `måndag`–`söndag`), och korta veckodagsförkortningar är **`Må, Ti, On, To, Fr, Lö, Sö`** (`We` = **`On`**, aldrig *Vi*!). Kontrollera att datumplatshållare inte inleds med veckodag (`"mån, 21 dec..."`) innan du skriver `"den %s"` — utelämna annars `"den"` (`"skapad %s"`).
   - Ordningstal: svenska använder **`:a`** efter 1 och 2 (utom 11 och 12 → `:e`), aldrig hårdkodat `{{number}}:e` för alla tal!
   - Tid: 24-timmarsklocka (`14:30`, aldrig `2:30 PM`). Om appen har en uttrycklig 12-timmarsväljare, använd kollisionsfria **`fm`** / **`em`** (`{time} fm`, `{time} em`). Sätt **inte** `"kl. {time}"` om `{time}` kan innehålla både datum och tid (t.ex. `20 dec. 2026 14:30`) — skriv i stället `"Försöker igen {time}"`.
   - Tal: **fast mellanslag** (`\u{a0}`) som tusentalsavgränsare och komma som decimaltecken (`25\u{a0}000`, `1\u{a0}250,50`) i formaterade visningstal och talformateringskod. **Undantag för inmatningsvalidering:** om en feltext anger vad användaren ska skriva in (t.ex. `"minst 0.001"`) och appens parser (`parse::<f64>()`, `parseFloat()`) kräver decimalpunkt, behåll `.` (`0.001`).
   - **Språkkod `sv` vs landskod `SE`:** ISO 639-1-koden för svenska är alltid **`sv`** (`sv-SE` / `sv_SE`). Koden **`se`** är **nordsamiska** — kontrollera alltid befintliga filer (t.ex. `relativetimeformat.js`) så ingen tidigare råkat förväxla `se` med `sv`.
4. **Skiljetecken:**
   - Svenska citattecken: raka `"` (i kod/JSON) eller typografiska `”…”` beroende på projektets konvention — blanda inte `“...”` och `„...”`.
   - Ellips: använd `…` (eller `...` om källspråket konsekvent använder tre punkter — matcha alltid källan exakt om CI kontrollerar ellipsparitet, men ta bort engelskt mellanslag före `...` i svensk löptext som `Beräknar...`).
   - Satsradning, samordning och prepositioner: undvik kommatecken mellan två huvudsatser (använd punkt), behåll `"som"` i samordningar (`samtidigt som eller innan`), använd **`före`** (inte *innan*) framför substantiv (`före varning`), och blanda inte `denna` och `det här` i samma mening.
   - Utropstecken och emojis: sparsamt! Svenska användare upplever ofta engelskans många utropstecken som påträngande, och flera projekt förbjuder emojis och utropstecken i rutinmeddelanden.
   - **Inga danska eller norska lånord:** Granska alltid mot norskt/danskt läckage när `nb`/`da` använts som referens (t.ex. `æ`/`ø`, *dokumenterer*, *gem*, *slet*, *kladde*, *vedhæft*, *indbakke*, *udbakke*, *nøglering*, *indstilling*).
5. **Plurals (ICU / gettext) och opluraliserade räknare:**
   - Svenska har två pluralformer: `one` (`n == 1`) och `other` (`n != 1`, inklusive `0`).
   - Exempel: `one: "{count} fil"`, `other: "{count} filer"`. (Om källan har `=0`, behåll den, t.ex. `=0: "Inga filer"`.)
   - **När källkoden saknar pluralhantering** (t.ex. `{count} {t('common.completed')}`, `"{{count}} of {{total}} selected"` eller `"+{{count}} added"`): använd varken en pluralform som skär sig vid `1` (*"1 slutförda"*) eller singular neutrum som skär sig vid `3` (*"3 av 5 valt"*, *"3 av 5 godkänt"*). Välj en antalsneutral konstruktion som fungerar för `0`, `1` och `N`: t.ex. `"Valda: {{count}} av {{total}}"`, `"Godkända: {{count}} av {{total}}"`, `"Tillagda: +{{count}}"`, `"Borttagna: −{{count}}"`, `"slutfört"` eller `"misslyckades"`.
   - **Räknarkolumner i tabeller:** En kolumnrubrik som visar ett antal (t.ex. `Failed Login`, `Associated`, `Eligible`, `Ungraded`) ska stå i **plural** på svenska (**`Misslyckade inloggningar`**, **`Kopplade`**, **`Behöriga`**, **`Obetygsatta`**).
6. **Undvik direkta översättningar av engelska felmönster:**
   - `"Failed to load users"` → `"Det gick inte att läsa in användare"` / `"Kunde inte ladda användare"` (inte *"Misslyckades att ladda användare"*).
   - `"Are you sure you want to delete this item?"` → `"Vill du ta bort det här objektet?"` (kortare och naturligare än *"Är du säker på att du vill…"* när det upprepas överallt, men båda fungerar).
   - `"Please enter a valid email"` → `"Ange en giltig e-postadress"` (svenska hoppar oftast över *"Vänligen"* i korta formulärvalideringar).
7. **Grammatiskt genus, `data` i plural och interna konsekvenspar (Språkrådet):**
   - **`data` som plural i IT-gränssnitt:** Skriv konsekvent plural (**`nya data`**, **`säkrade data`**, **`krypterade data`**, **`olästa data`**, **`känsliga data`**, **`råa data`**); om det syftar på en enskild namngiven post, skriv **`säkrad datapost`**.
   - **Blandat genus vid snedstreck:** Undvik konstruktioner som *`inget TLS-certifikat/nyckel`* (ett *certifikat*, en *nyckel*) — omformulera till **`varken TLS-certifikat eller nyckel`** eller **`TLS-certifikat/nyckel saknas`**.
   - **Konsekvenspar:** Håll samma linje genom hela katalogen: **`kommaseparerad`** (inte blandat med *kommaavgränsad*), **`ladda` / `ladda om` / `ladda ur`** för insticksmoduler och skript vs **`läsa in`** för filer och certifikat, samt **`underprocess`** (inte *barnprocess*).
