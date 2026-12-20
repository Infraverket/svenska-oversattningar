# PR-mall och manuell installationsguide

## 1. Mall för Pull Request (engelska, till upstream)

Anpassa detaljerna till projektet och ta bort rader som inte är relevanta. Håll tonen saklig, hjälpsam och kortfattad.

```markdown
## Summary

Adds a complete Swedish (`sv`) translation for <Project Name> (<version or commit>).

### Scope & Coverage
- **Keys translated:** <X>/<X> (100% parity with English source)
- **Files added/updated:**
  - `<path/to/sv.json>` — Swedish translation catalog
  - `<path/to/locale-registry>` — registers `sv` (`Svenska`) in the language switcher *(if applicable)*

### Notable Fixes (Before → After) *(include when refining an existing Swedish file)*
| Key / English | Was (`sv`) | Now (`sv`) | Why |
|---|---|---|---|
| `<key or source>` | `<old mistranslation>` | `<fixed Swedish>` | `<brief reason>` |

### Quality & Verification
- Reviewed ambiguous UI strings against component source code to ensure accurate domain terminology and grammar (imperative buttons, sentence case, Swedish compound words, natural error messages).
- Preserved all interpolation placeholders (`{...}`, `{{...}}`, `%s`), ICU plural rules (`one`/`other`), HTML/Markdown tags, and escape sequences.
- Verified with automated i18n checks:
  - `<command run, e.g. python3 validate_i18n.py ... / npm run lint / npm run build>` — **0 errors**

### Transparency
This translation was drafted with AI assistance guided by a Swedish software localization glossary and source-context inspection, followed by a dedicated review pass and automated validation. Feedback from native Swedish speakers or maintainers is very welcome — I'm happy to adjust any phrasing or maintain updates going forward.

---
*Contributed by Claes Norin as part of [Infraverket](https://infraverket.eu/oversattningar/)'s Swedish open-source localization initiative (Norin Media AB).*
```

---

## 2. Mall för `SVENSKA.md` (om en PR dröjer eller aldrig mergas)

Lägg **inte** in `SVENSKA.md` i själva PR-branchen till upstream! Lägg den på en separat branch (t.ex. `infraverket-sv`) eller i ett separat språkpaket-repo under `github.com/Infraverket/<projekt>-sv` så att svenska användare ändå kan använda översättningen direkt.

```markdown
# Svensk översättning för <Projektnamn>

Den här svenska översättningen (`sv`) är framtagen inom [Infraverkets översättningsinitiativ](https://infraverket.eu/oversattningar/).

- **Programvara i katalogen:** https://infraverket.eu/programvara/<slug>/
- **Upstream-projekt:** <upstream repo URL>
- **Pull Request:** <PR URL>
- **Status:** <Öppen PR / Fristående språkpaket>
- **Baserad på version:** <vX.Y.Z / commit>

## Manuell installation (innan översättningen mergats upstream)

1. Ladda ner språkfilen `<sv.json / sv.po>` från det här arkivet.
2. Placera/montera filen enligt programmets dokumentation:
   ```bash
   # Exempel (t.ex. Docker bind-mount eller språkmappskopiering)
   ```
3. Starta om tjänsten och välj **Svenska** under inställningar.

## Rapportera fel eller föreslå bättre ordval

Hittar du ett konstigt ordval, särskrivning eller avklippt knapp? Öppna gärna ett issue här eller mejla `info@infraverket.eu`.
```
