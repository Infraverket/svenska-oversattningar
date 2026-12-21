#!/usr/bin/env python3
"""
Validering av JSON-baserade språkfiler för Infraverkets översättningsinitiativ.

Kontrollerar en svensk språkfil mot källspråket (normalt engelska):
  - 100 % nyckelmatchning (saknade och extra nycklar)
  - Inga tomma strängar (där källan inte är tom)
  - Bevarade platshållare ({0}, {var}, {{var}}, %{var}, ${var}, %s/%d/%1$s, %VAR%, [[[VAR]]], $t(...))
  - Paraglide v2-pluralarrayer (typparitet, declarations/selectors/match-nycklar samt validering av varje gren)
  - Balanserade HTML-taggar jämfört med källan (samt trasiga taggar som < br / >)
  - Läckta auto-översättningsprompter (t.ex. instruktionstext som hamnat i en UI-sträng)
  - Bevarade Markdown-länkmål och backtick-kodblock
  - Förbjudet genitiv-s på produkt- och varumärkesnamn (--brand + kända tekniknamn)
  - Varning för engelskt -s/genitiv på platshållare ({{brandName}}s, {{entity}}s)
  - Varning för svenska trippelkonsonanter (t.ex. Måtttyp, Etiketttyp, fjärrregister)
  - Varning för svengelska/stilfel, dubbelpluraler (hooksen/tokensen), GUI/TUI 'bar' -> 'list'-homonymer samt decimalkomma i inmatningsvalidering (0.001 vs 0,001)
  - Varning för opluraliserade svenska räknaretiketter ({{count}} slutförda/valda m.fl.)
  - Varning för tappade/tillagda inledande eller avslutande mellanslag i inline-fragment
  - Varning för strängar som är identiska med källspråket (för manuell granskning)
  - Varning för kraftig längdökning på korta UI-etiketter (knappar/flikar)

Användning:
  python3 scripts/validate_i18n.py en.json sv.json --brand "Open Notebook"
  python3 scripts/validate_i18n.py en.json sv.json --strict
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

# Vanliga icke-ICU-platshållarformat i i18next, vue-i18n, printf, SnappyMail, MeshCentral m.fl.
# (Enkla {0}/{var} och ICU {count, plural, ...} hanteras separat av _extract_icu_placeholders.)
NON_ICU_PLACEHOLDER_PATTERNS = [
    re.compile(r"\[\[\[[\w.-]+\]\]\]"),           # [[[USERNAME]]] (MeshCentral m.fl.)
    re.compile(r"\{\{\s*[\w.-]+\s*\}\}"),         # {{name}}
    re.compile(r"%\{[\w.-]+\}"),                  # %{name}
    re.compile(r"\$\{[\w.-]+\}"),                 # ${name}
    re.compile(r"\$t\([^)]+\)"),                  # $t(key)
    re.compile(r"%[A-Z][A-Z0-9_]*%"),             # %COUNT% (SnappyMail m.fl.)
    re.compile(r"%(?:\d+\$)?[-+#0]*\d*(?:\.\d+)?[sdifuxXoegG]\b"),  # %s, %1$s, %d (ej "% om" / "% done")
]

HTML_TAG_RE = re.compile(r"</?([a-zA-Z][a-zA-Z0-9-]*)(?:\s[^>]*)?/?>")
KNOWN_HTML_TAGS = {
    "a", "abbr", "b", "blockquote", "br", "button", "cite", "code", "dd", "del",
    "details", "dfn", "div", "dl", "dt", "em", "figcaption", "figure", "footer",
    "form", "h1", "h2", "h3", "h4", "h5", "h6", "header", "hr", "i", "iframe",
    "img", "input", "ins", "kbd", "label", "li", "link", "main", "mark", "nav",
    "ol", "option", "p", "pre", "q", "s", "samp", "section", "select", "small",
    "span", "strong", "sub", "summary", "sup", "svg", "table", "tbody", "td",
    "textarea", "tfoot", "th", "thead", "time", "tr", "u", "ul", "var", "wbr",
}
MALFORMED_HTML_TAG_RE = re.compile(
    r"<\s+/?\s*[a-zA-Z][a-zA-Z0-9-]*(?:\s[^>]*)?/?>|</?[a-zA-Z][a-zA-Z0-9-]*(?:\s[^>]*)?/\s+>"
)
MD_LINK_URL_RE = re.compile(r"\]\(([^)]+)\)")
CODE_SPAN_RE = re.compile(r"`([^`]+)`")
URL_RE = re.compile(r"(?:https?://|www\.)\S+", re.IGNORECASE)

# Ord som ofta medvetet lämnas oförändrade på svenska (minskar brus i varningar).
ALLOW_IDENTICAL = {
    "ok", "api", "cli", "mcp", "url", "uri", "ip", "dns", "ssh", "tls", "ssl",
    "http", "https", "smtp", "imap", "ldap", "oidc", "oauth", "saml", "sso",
    "json", "yaml", "xml", "csv", "sql", "html", "css", "pdf", "png", "svg",
    "git", "github", "gitlab", "docker", "kubernetes", "cron", "webhook",
    "webhooks", "token", "tokens", "cache", "proxy", "status", "version",
    "server", "admin", "id", "uuid", "jwt", "2fa", "totp", "rss", "atom",
    "markdown", "regex", "beta", "alpha", "pro", "enterprise", "team",
    "offline", "online", "logo", "favicon", "theme", "slug", "port", "host",
}

# Kända teknik- och tjänstenamn som aldrig ska få svenskt genitiv-s i UI-texter.
# Utökas vid körning med projektets egna produktnamn via --brand "<Namn>".
DEFAULT_BRANDS = [
    "GitHub", "GitLab", "Docker", "OpenAI", "Anthropic", "Google", "Gemini",
    "Ollama", "Markdown", "YouTube", "Spotify", "Telegram", "WeChat", "Discord",
    "Slack", "Notion", "Obsidian", "SurrealDB", "Docling", "Firecrawl",
    "Crawl4AI", "Cloudflare", "Vercel", "Supabase", "PostgreSQL", "MinIO",
    "Raycast", "OpenRouter", "Hugging Face", "LangChain", "Perplexity",
    "Mistral", "DeepSeek", "Groq", "Stripe", "PayPal", "Apple", "Android",
    "SiYuan", "Zotero", "VS Code", "Rust", "Electron", "Figma", "Photoshop",
    "After Effects", "Premiere Pro", "Blender", "OpenEXR", "ArtCraft", "Microsoft",
    "Logseq", "Rakazo", "PDFCraft", "lightNVR", "Strapi", "Vendure",
    "Hoppscotch", "OpenMetadata", "MeshCentral", "ZoneMinder", "Mailu",
    "Admidio", "Moodle", "Airflow", "BigQuery", "Snowflake", "Databricks",
    "Redshift", "Kafka", "Lingui", "Eclipse Theia", "Theia", "PrusaSlicer",
    "Chamilo", "OpenHands", "SnappyMail", "Grav", "Frappe Books", "Frappe",
    "Qwen", "TryPost", "Arch Linux", "Postman", "Insomnia", "OpenAPI",
    "Swagger", "Nextcloud", "Kolab", "VirusTotal", "Intel AMT", "MeshAgent",
    "Symfony", "Twig", "Okta", "Auth0", "Azure", "Looker", "Tableau",
    "Power BI", "Jira", "RustDesk", "Payload", "Easy!Appointments",
    "CISO Assistant", "Miniflux", "Vibe", "Anarlog", "FreshRSS", "RustFS",
    "Strata", "Wayland", "PipeWire", "Bitwarden", "1Password", "KeePass",
    "DuckDuckGo", "AWS", "KDE", "LocalSend", "CalDAV", "Matomo", "Jitsi",
    "Electerm", "Harbor", "Semaphore", "WeeChat", "Ghostfolio", "ZeroClaw",
    "Rill", "GlitchTip", "nanobot", "SolidCraft", "solidcore", "Ansible",
    "Terraform", "OpenTofu", "DuckDB", "ClickHouse", "Sentry", "Trivy",
    "Helm", "Kubernetes", "Spree", "Mailcow", "MapStore", "NeoMutt",
    "FreeScout", "HeyForm", "Docmost", "Kestra", "Goose", "OpenClockwork",
]

# Svenska pluralbundna eller singularbundna particip/adjektiv direkt efter opluraliserad räknare.
UNPLURALIZED_COUNT_RE = re.compile(
    r"(?:"
    r"(?:\{\{\s*\w+\s*\}\}|\{\s*\w+\s*\}|%[sd])\s+"
    r"(?:slutförda|valda|klara|misslyckade|markerade|aktiva|tillgängliga|uppladdade|sparade|tillagda|borttagna|godkända)"
    r"|"
    r"(?:\{\{\s*\w+\s*\}\}|\{\s*\w+\s*\}|%[sd])\s+av\s+(?:\{\{\s*\w+\s*\}\}|\{\s*\w+\s*\}|%[sd])\s+"
    r"(?:valt|godkänt|slutfört|markerat|tillagt|borttaget)"
    r")\b",
    re.IGNORECASE,
)

# Vanligt danskt/norskt läckage när nb/da använts som referensspråk.
NORDIC_LEAK_RE = re.compile(
    r"[æøÆØ]|\b(?:dokumenterer|vedhæft\w*|indbakke\w*|udbakke\w*|nøglering\w*|indstilling\w*|kladde\w*|lagre|slette|adgangskode\w*|bruger\w*|forældre\w*|foreldre\w*|vennligst|venligst|annuller\w*|oprett\w*)\b",
    re.IGNORECASE,
)

# Vanliga svengelska-, stav- och läckagefel vi fångat i riktiga PR-granskningar.
SWEDISH_STYLE_RE = re.compile(
    r"\b(?:avgruppera|har\s+saknade|besök\w*\s+(?:följande\s+|denna\s+|den\s+här\s+)?länk\w*|okej|webläsare\w*|misslyckades\s+att"
    r"|vänligen|autodetektera\w*|hitills|updater\w*|raporter\w*|transkibering\w*|misslydades|collectie\w*"
    r"|huvudlöst\s+läge|faller\s+tillbaka\s+på|datum\s+(?:tillagt|uppdaterat)"
    r"|hooksen|tokensen|webhooksen|pluginsen|promptsen"
    r"|saknade\s+\w*inställningar|fyllnadsriktning\w*|returkodflagga\w*|barnprocess\w*|kommaavgränsad\w*"
    r"|du\s+dödades\s+av|lista\s+över\s+lister|körande\s+\w+-instans\w*)\b"
    r"|\b(?:är|om)\s+off(?![\wÅÄÖåäö-])"
    r"|\bmellan\b[^.,!?;]{1,40}\btill\b(?!\s+exempel\b)"
    r"|\bbild/\*|\bprogram/pdf\b",
    re.IGNORECASE,
)

# GUI/TUI 'bar' översatt som 'list' (krockar med 'lista' / 'listobjekt' = <li>; använd 'fält'/'fältobjekt'/'statusfält').
BAR_LIST_SV_RE = re.compile(
    r"\b(?:status|titel|inmatnings|hjälp|rot|verktygs|sid|meny|navigerings)list(?:en|er|erna)?\b|\blistobjekt\w*\b",
    re.IGNORECASE,
)

# Inmatningsvalidering med decimalpunkt i engelskan (t.ex. "must be at least 0.001") där decimalkomma kan bryta parse::<f64>()/parseFloat().
INPUT_VALIDATION_EN_RE = re.compile(
    r"\b(?:must\s+be|at\s+least|at\s+most|greater\s+than|less\s+than|between|minimum|maximum|enter\s+(?:a\s+)?(?:number|value))\b",
    re.IGNORECASE,
)
EN_DECIMAL_RE = re.compile(r"(?<![\w.])\d+\.\d+(?![\w.])")

# Oavsiktligt blanksteg direkt före punkt, komma, kolon eller semikolon (t.ex. fransk/tysk skiljeteckenläcka).
STRAY_PUNCT_SPACE_RE = re.compile(r"[^\s([{\u00a0] [.,:;](?=\s|$)(?!\.\.)")

# Läckta auto-översättningsprompter som råkat hamna i en UI-sträng (t.ex. Payload CMS general.restoring).
LEAKED_PROMPT_RE = re.compile(
    r"(?:Respektera\s+innebörden\s+av\s+den\s+ursprungliga\s+texten|Here\s+is\s+a\s+list\s+of\s+common|Translate\s+the\s+following\s+text|As\s+an\s+AI\s+language\s+model)",
    re.IGNORECASE,
)

# Engelskt plural-/genitiv-s direkt efter en platshållare ({{brandName}}s, {{entity}}s, {0}s).
PLACEHOLDER_GENITIVE_RE = re.compile(
    r"(?:\{\{\s*[\w.-]+\s*\}\}|\{\s*(?:[a-zA-Z_][\w.-]*|\d+)\s*\}|\$\{[\w.-]+\})s(?![\wÅÄÖåäö-])"
)

# Tre likadana gemena konsonanter i följd inuti ett svenskt ord (t.ex. Måtttyp, Etiketttyp, fjärrregister).
TRIPLE_CONSONANT_RE = re.compile(r"\b[A-Za-zÅÄÖåäö]*([bcdfghjklmnpqrstvwxz])\1\1[a-zåäö]+\b")


def flatten(obj: Any, prefix: str = "") -> dict[str, Any]:
    out: dict[str, Any] = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            key = f"{prefix}.{k}" if prefix else str(k)
            if isinstance(v, dict):
                out.update(flatten(v, key))
            else:
                out[key] = v
    else:
        out[prefix] = obj
    return out


def _extract_icu_placeholders(text: str) -> list[str]:
    """Extrahera {0}/{var} och ICU-variabler ({var, plural/select/...}) utan falska träffar på greninnehåll som one {Day}."""
    found: list[str] = []
    i = 0
    n = len(text)
    icu_head = re.compile(r"^\s*([a-zA-Z_][\w.-]*|\d+)\s*(?:,\s*(number|date|time|plural|select|selectordinal)\b)?")
    while i < n:
        if text[i] != "{":
            i += 1
            continue
        # Hitta matchande avslutande '}' på samma nivå
        depth = 0
        j = i
        while j < n:
            if text[j] == "{":
                depth += 1
            elif text[j] == "}":
                depth -= 1
                if depth == 0:
                    break
            j += 1
        if depth != 0:
            i += 1
            continue
        inner = text[i + 1 : j]
        m = icu_head.match(inner)
        if m:
            var = m.group(1)
            kind = m.group(2)
            rest = inner[m.end() :].strip()
            if kind is None and rest == "":
                found.append("{" + var + "}")
            elif kind in {"number", "date", "time"}:
                found.append("{" + var + "}")
            elif kind in {"plural", "select", "selectordinal"}:
                found.append("{" + var + "}")
                # Plocka enbart variabler inuti grenarnas { ... }-block
                k = m.end()
                while k < len(inner):
                    if inner[k] == "{":
                        bdepth = 0
                        bstart = k + 1
                        while k < len(inner):
                            if inner[k] == "{":
                                bdepth += 1
                            elif inner[k] == "}":
                                bdepth -= 1
                                if bdepth == 0:
                                    break
                            k += 1
                        if bdepth == 0:
                            found.extend(_extract_icu_placeholders(inner[bstart:k]))
                    k += 1
        i = j + 1
    return found


def extract_placeholders(text: str) -> Counter[str]:
    found: list[str] = []
    # Undvik dubbelträffar genom att extrahera dubbla måsvingar m.fl. först
    cleaned = text
    for pat in NON_ICU_PLACEHOLDER_PATTERNS:
        for m in pat.finditer(cleaned):
            found.append(m.group(0))
        cleaned = pat.sub(" ", cleaned)
    # Enkla {0}/{var} och nästlade ICU {count, plural, one {...} other {...}}
    found.extend(_extract_icu_placeholders(cleaned))
    return Counter(found)


def extract_html_tags(text: str) -> Counter[str]:
    tags: list[str] = []
    for m in HTML_TAG_RE.finditer(text):
        raw = m.group(0)
        name = m.group(1).lower()
        # Ignorera bokstavliga vinkelparenteser runt platshållartext (t.ex. "<No {{label}}>" -> "<Ingen {{label}}>")
        # när taggnamnet inte är en känd HTML-tagg och saknar HTML-attribut ("=") eller egen stängning ("</" / "/>").
        is_closing_or_self = raw.startswith("</") or raw.endswith("/>")
        has_attr = "=" in raw
        has_space = " " in raw
        if has_space and not has_attr and not is_closing_or_self and name not in KNOWN_HTML_TAGS:
            continue
        kind = "close" if raw.startswith("</") else ("self" if raw.endswith("/>") else "open")
        tags.append(f"{kind}:{name}")
    return Counter(tags)


def load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"FEL: Kunde inte läsa JSON från {path}: {exc}", file=sys.stderr)
        sys.exit(2)


def build_brand_patterns(extra_brands: list[str]) -> list[tuple[str, re.Pattern[str]]]:
    seen: set[str] = set()
    patterns: list[tuple[str, re.Pattern[str]]] = []
    for raw in [*extra_brands, *DEFAULT_BRANDS]:
        name = raw.strip()
        if not name or name in seen or name[-1].lower() in {"s", "x", "z"}:
            continue
        seen.add(name)
        pat = re.compile(rf"(?<![\wÅÄÖåäö]){re.escape(name)}s(?![\wÅÄÖåäö-])")
        patterns.append((name, pat))
    return patterns


def _validate_string_pair(
    k: str,
    sv: str,
    tv: str,
    brand_patterns: list[tuple[str, re.Pattern[str]]],
    errors: list[str],
    warnings: list[str],
) -> None:
    if sv.strip() and not tv.strip():
        errors.append(f"[TOM STRÄNG] {k}")
        return

    if LEAKED_PROMPT_RE.search(tv) and not LEAKED_PROMPT_RE.search(sv):
        errors.append(f"[LÄCKT PROMPT] {k}: misstänkt läckt LLM-instruktion i '{tv[:90]}...'")
    elif len(sv.strip()) <= 40 and len(tv.strip()) >= 250:
        warnings.append(f"[LÄCKT PROMPT?] {k}: extrem längdökning ({len(sv)} -> {len(tv)} tecken)")

    src_ph = extract_placeholders(sv)
    tgt_ph = extract_placeholders(tv)
    if src_ph != tgt_ph:
        errors.append(
            f"[PLATSHÅLLARE] {k}: källa={dict(src_ph)} vs mål={dict(tgt_ph)}"
        )

    src_tags = extract_html_tags(sv)
    tgt_tags = extract_html_tags(tv)
    if src_tags != tgt_tags:
        errors.append(
            f"[HTML-TAGGAR] {k}: källa={dict(src_tags)} vs mål={dict(tgt_tags)}"
        )

    m_bad_html = MALFORMED_HTML_TAG_RE.search(tv)
    if m_bad_html and not MALFORMED_HTML_TAG_RE.search(sv):
        errors.append(
            f"[HTML-TAGG/SYNTAX] {k}: trasig HTML-tagg '{m_bad_html.group(0)}' i '{tv}'"
        )

    src_urls = MD_LINK_URL_RE.findall(sv)
    tgt_urls = MD_LINK_URL_RE.findall(tv)
    if src_urls != tgt_urls:
        errors.append(f"[MARKDOWN-LÄNK] {k}: källa={src_urls} vs mål={tgt_urls}")

    # Kontrollera förbjudet genitiv-s på produkt- och varumärkesnamn
    for brand, bpat in brand_patterns:
        if bpat.search(tv) and not bpat.search(sv):
            errors.append(
                f"[VARUMÄRKE/GENITIV] {k}: '{brand}s' i '{tv}' (skriv om med preposition i stället)"
            )

    # Flagga engelskt -s/genitiv klistrat direkt på en platshållare ({{brandName}}s, {{entity}}s, {{name}}s)
    # (hoppa över kompakta sekundangivelser som "{{count}}s" när källan själv har exakt samma mönster)
    m_ph_gen = PLACEHOLDER_GENITIVE_RE.search(tv)
    if m_ph_gen:
        tok = m_ph_gen.group(0)
        is_seconds_unit = tok in sv and bool(
            re.search(r"(?:count|sec|secs|second|seconds|time|duration|delay|timeout|ttl)", tok, re.IGNORECASE)
        )
        if not is_seconds_unit:
            warnings.append(
                f"[PLATSHÅLLARE/GENITIV] {k}: '{tok}' i '{tv}' (skriv om utan -s direkt efter platshållare)"
            )

    # Flagga svenska trippelkonsonanter (t.ex. Måtttyp, Etiketttyp, fjärrregister)
    tv_prose = CODE_SPAN_RE.sub(" ", URL_RE.sub(" ", tv))
    m_triple = TRIPLE_CONSONANT_RE.search(tv_prose)
    if m_triple and m_triple.group(0) not in sv:
        warnings.append(
            f"[TRIPPELKONSONANT] {k}: '{m_triple.group(0)}' i '{tv}' (använd bindestreck eller omformulera)"
        )

    # Flagga oavsiktligt blanksteg före punkt, komma, kolon eller semikolon (fransk/tysk läcka)
    sv_prose = CODE_SPAN_RE.sub(" ", URL_RE.sub(" ", sv))
    m_punct = STRAY_PUNCT_SPACE_RE.search(tv_prose)
    if m_punct and not STRAY_PUNCT_SPACE_RE.search(sv_prose):
        warnings.append(
            f"[SKILJETECKEN/MELLANSLAG] {k}: '{m_punct.group(0)}' i '{tv}'"
        )

    # Flagga tappade eller tillagda inledande/avslutande mellanslag i korta inline-fragment
    if "\n" not in sv and "\n" not in tv and sv.strip() and tv.strip() and len(sv.strip()) <= 35:
        if sv.startswith(" ") != tv.startswith(" ") or sv.endswith(" ") != tv.endswith(" "):
            warnings.append(
                f"[MELLANSLAG] {k}: inledande/avslutande blanksteg skiljer sig mot källan ('{sv}' vs '{tv}')"
            )

    # Flagga opluraliserade räknare med pluralbundet svenskt particip/adjektiv
    if UNPLURALIZED_COUNT_RE.search(tv) and not re.search(r"(?:_(zero|one|two|few|many|other)|\.match\.[^.]+)$", k):
        warnings.append(
            f"[PLURAL/RÄKNARE] {k}: '{tv}' (kontrollera vad som visas vid antal = 1)"
        )

    # Flagga misstänkt danskt/norskt läckage (när det inte redan finns i källtexten)
    m_nordic = NORDIC_LEAK_RE.search(tv)
    if m_nordic and not NORDIC_LEAK_RE.search(sv):
        warnings.append(
            f"[NORDISKT LÄCKAGE] {k}: '{m_nordic.group(0)}' i '{tv}'"
        )

    # Flagga vanliga svengelska-/stilfel från verkliga PR-granskningar
    m_style = SWEDISH_STYLE_RE.search(tv)
    if m_style:
        warnings.append(
            f"[SVENGELSKA/STIL] {k}: '{m_style.group(0)}' i '{tv}'"
        )
    if re.search(r"\bYou(?:'re|\s+are)\s+viewing\b", sv, re.IGNORECASE) and re.search(
        r"\bDu\s+visar\b", tv, re.IGNORECASE
    ):
        warnings.append(
            f"[SVENGELSKA/STIL] {k}: 'Du visar' för 'You are viewing' i '{tv}' (använd 'Du tittar på' / 'Den här sidan visas')"
        )

    # Flagga GUI/TUI 'bar' översatt som 'list'/'listobjekt' när källan har 'bar' (och inte 'list')
    m_bar = BAR_LIST_SV_RE.search(tv)
    if (
        m_bar
        and re.search(r"\bbars?\b", sv, re.IGNORECASE)
        and not re.search(r"\blists?\b", sv, re.IGNORECASE)
    ):
        warnings.append(
            f"[SVENGELSKA/STIL] {k}: '{m_bar.group(0)}' för engelskt 'bar' i '{tv}' (överväg 'fält'/'fältobjekt'/'statusfält' så det inte krockar med 'lista')"
        )

    # Påminn om att kontrollera parsern när decimalpunkt i inmatningsvalidering gjorts om till decimalkomma
    if INPUT_VALIDATION_EN_RE.search(sv):
        for dm in EN_DECIMAL_RE.finditer(sv):
            en_num = dm.group(0)
            sv_comma = en_num.replace(".", ",")
            if sv_comma in tv and en_num not in tv:
                warnings.append(
                    f"[DECIMAL/PARSER] {k}: '{en_num}' -> '{sv_comma}' i inmatningsvalidering '{tv}' (kontrollera i källkoden om parsern accepterar decimalkomma eller kräver punkt)"
                )
                break

    # Kontrollera korta strängar som råkat bli oproportionerligt långa (knappar/flikar)
    if 3 <= len(sv.strip()) <= 20 and len(tv.strip()) > max(len(sv.strip()) * 2.2, len(sv.strip()) + 14):
        warnings.append(
            f"[LÄNGD] {k}: '{sv}' ({len(sv)}) -> '{tv}' ({len(tv)})"
        )

    # Flagga identiska strängar som inte är självklara undantag
    norm = sv.strip().lower()
    if sv.strip() == tv.strip() and len(sv.strip()) >= 3:
        if norm not in ALLOW_IDENTICAL and not re.fullmatch(r"[\d\s.,:/%+-]+", sv.strip()):
            warnings.append(f"[IDENTISK] {k}: '{sv}'")


def _validate_paraglide_list(
    k: str,
    sv: list[Any],
    tv: list[Any],
    brand_patterns: list[tuple[str, re.Pattern[str]]],
    errors: list[str],
    warnings: list[str],
) -> None:
    if len(sv) != len(tv):
        errors.append(f"[PARAGLIDE/LISTA] {k}: längd källa={len(sv)} vs mål={len(tv)}")
        return
    for idx, (si, ti) in enumerate(zip(sv, tv)):
        if isinstance(si, dict) and isinstance(ti, dict) and "match" in si:
            if si.get("declarations") != ti.get("declarations"):
                errors.append(f"[PARAGLIDE/DECLARATIONS] {k}[{idx}]: avvikande declarations")
            if si.get("selectors") != ti.get("selectors"):
                errors.append(f"[PARAGLIDE/SELECTORS] {k}[{idx}]: avvikande selectors")
            sm = si.get("match", {})
            tm = ti.get("match", {})
            if not isinstance(sm, dict) or not isinstance(tm, dict):
                errors.append(f"[PARAGLIDE/MATCH] {k}[{idx}]: match måste vara objekt")
                continue
            if set(sm.keys()) != set(tm.keys()):
                errors.append(
                    f"[PARAGLIDE/MATCH-NYCKLAR] {k}[{idx}]: källa={sorted(sm)} vs mål={sorted(tm)}"
                )
            for mk in sorted(set(sm.keys()) & set(tm.keys())):
                if isinstance(sm[mk], str) and isinstance(tm[mk], str):
                    _validate_string_pair(f"{k}[{idx}].match.{mk}", sm[mk], tm[mk], brand_patterns, errors, warnings)
        elif isinstance(si, str) and isinstance(ti, str):
            _validate_string_pair(f"{k}[{idx}]", si, ti, brand_patterns, errors, warnings)


def validate(
    source_path: Path,
    target_path: Path,
    extra_brands: list[str] | None = None,
) -> tuple[list[str], list[str], dict[str, int]]:
    src = flatten(load_json(source_path))
    tgt = flatten(load_json(target_path))
    brand_patterns = build_brand_patterns(extra_brands or [])

    errors: list[str] = []
    warnings: list[str] = []

    missing = sorted(set(src.keys()) - set(tgt.keys()))
    extra = sorted(set(tgt.keys()) - set(src.keys()))
    for k in missing:
        errors.append(f"[SAKNAD NYCKEL] {k}")
    for k in extra:
        errors.append(f"[EXTRA NYCKEL] {k}")

    common = sorted(set(src.keys()) & set(tgt.keys()))
    for k in common:
        sv = src[k]
        tv = tgt[k]

        if type(sv) is not type(tv):
            errors.append(f"[TYPFEL] {k}: källa är {type(sv).__name__}, mål är {type(tv).__name__}")
            continue

        if isinstance(sv, list):
            _validate_paraglide_list(k, sv, tv, brand_patterns, errors, warnings)
            continue

        if not isinstance(sv, str):
            continue

        _validate_string_pair(k, sv, tv, brand_patterns, errors, warnings)

    stats = {
        "source_keys": len(src),
        "target_keys": len(tgt),
        "missing": len(missing),
        "extra": len(extra),
        "errors": len(errors),
        "warnings": len(warnings),
    }
    return errors, warnings, stats


def main() -> int:
    parser = argparse.ArgumentParser(description="Validera svensk JSON-översättning mot källspråk.")
    parser.add_argument("source", type=Path, help="Källspråksfil (t.ex. en.json)")
    parser.add_argument("target", type=Path, help="Målspråksfil (t.ex. sv.json)")
    parser.add_argument("--brand", action="append", default=[], help="Produktnamn/varumärke som aldrig får genitiv-s (kan anges flera gånger)")
    parser.add_argument("--strict", action="store_true", help="Returnera felkod även vid varningar")
    parser.add_argument("--max-warnings", type=int, default=40, help="Max antal varningar att skriva ut")
    args = parser.parse_args()

    errors, warnings, stats = validate(args.source, args.target, extra_brands=args.brand)

    print(
        f"Nycklar: {stats['target_keys']}/{stats['source_keys']} "
        f"(saknade: {stats['missing']}, extra: {stats['extra']})"
    )
    print(f"Fel: {stats['errors']} | Varningar: {stats['warnings']}")

    if errors:
        print("\n--- FEL ---")
        for e in errors:
            print(f"  {e}")

    if warnings:
        print("\n--- VARNINGAR (granska manuellt) ---")
        for w in warnings[: args.max_warnings]:
            print(f"  {w}")
        if len(warnings) > args.max_warnings:
            print(f"  ... och {len(warnings) - args.max_warnings} varningar till")

    if errors or (args.strict and warnings):
        return 1
    print("\nOK: Teknisk validering godkänd.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
