# CLAUDE.md

Immaculate Grid Engine is the repo; **GachaGrid** (gachagrid.com) is the live
product built on it. Four games: Genshin Impact, Honkai: Star Rail, Brawl
Stars, Clash Royale. Read `docs/OVERVIEW.md` first; `docs/ARCHITECTURE.md`
is the long reference (search it by heading, don't read it whole).

## Where current state lives

Don't trust memory or old notes for "what's shipped / what's pending". Check:

- **Roster status per game:** `docs/ROADMAP.md`, section "Live content
  tracker (ongoing)". Lists what each game is current through and what's
  pending. Update it on every roster pass.
- **Player-facing history:** `frontend/src/data/changelog.ts` (newest first).
- **"Released up through X" notes:** `frontend/src/config/gameHelpNotes.tsx`.
- **What actually shipped:** `git log`. Commits are one feature each.
- **Feature/phase status:** the `[COMPLETE]` markers and Backlog in
  `docs/ROADMAP.md`.

If you finish work that changes any of the above, update that file in the
same commit.

## Layout

```
backend/     Spring Boot 4 / Java 21 / Hibernate 7 / Jackson 3, Postgres
frontend/    React 19 / TypeScript / Vite / Tailwind v4
ingestion/   One pipeline per game: fetch -> normalize.py -> download_icons.py
docs/        OVERVIEW, ARCHITECTURE, ROADMAP
```

## Commands

- Backend tests: `cd backend && ./mvnw test` (some tests need the local
  `grid-postgres` Docker container running; start it with
  `docker start grid-postgres`).
- Backend run: `./mvnw spring-boot:run`, add
  `-Dspring-boot.run.profiles=load-data` to upsert rosters into local Postgres.
- Frontend: `cd frontend && npm run build` (runs `tsc -b`) and `npm run lint`.
- Ingestion Python: `ingestion/.venv/Scripts/python.exe` (no numpy in it; PIL
  is available). Star Rail's fetch step is Node (`ingestion/starrail/fetch_star_rail.js`).
- Local DB queries: `docker exec grid-postgres psql -U grid -d immaculate_grid -c "..."`.

## Deploying

- Pushing to `main` auto-deploys the backend (Render, Docker) and the
  frontend (Cloudflare Workers).
- Roster changes also need a prod data load: the user runs
  `backend/load-prod-data.ps1` themselves. Never read its saved credentials
  under `%USERPROFILE%\.gachagrid\`.
- Icon-only changes are frontend-only and need no prod load.

## Adding new content (characters, brawlers, cards)

- Wait until the patch is actually live; APIs and icon CDNs lag releases.
- Run that game's pipeline, copy `ingestion/<game>/output/<game>_entities.json`
  to `backend/src/main/resources/`, and copy the new icons to
  `frontend/public/<game>/icons/`. Never hand-edit the resources JSON.
- Genshin has a full runbook in `ingestion/genshin/README.md`.
- Also update the ROADMAP tracker, `changelog.ts`, and `gameHelpNotes.tsx`.
- **Never truncate `puzzles`.** Each Daily's `cellSolutions` is the permanent
  answer key behind Archive, stats and collections.
- Multi-form entities (Traveler, Trailblazer, March 7th, CR Evo/Hero forms)
  and category values need hand-curation; ask the user about judgment calls
  (release year rule, tags, affiliations).

## Conventions and gotchas

- `GridItem` ids are namespaced `"{gameId}:{slug}"`. Any new pipeline must
  follow this or names that exist in two games (e.g. Amber) silently collide.
- Schema is Hibernate `ddl-auto=update` only, no migrations. It never drops
  constraints and can't add a `NOT NULL` column to a non-empty table. Check
  the real DB rather than assuming it reconciled.
- Any query on `(gameId, puzzleDate)` must also filter by `mode` (Daily and
  Unlimited share the date field).
- Stats, streaks and collections are computed live from attempts. Don't add
  caches or stored counters without asking.
- Frontend per-game config is in `config/games.ts`, `config/collection.tsx`
  and `CategoryChip.tsx` (keyed by `(game, label)`).
- After any layout change, check overflow at 320, 360, 375, 390, 414 and 430px
  widths, not just desktop.
- Backend secrets are Windows User env vars. If the backend suddenly fails on
  credentials, the host terminal/IDE probably predates the change and needs
  a full restart.

## Writing style

- Commits: `feat:`, `fix:`, `chore:`, `docs:`, `style:`, `perf:` followed by
  a capitalized imperative summary, then a body explaining why.
- Docs, changelog entries and README: short sentences, avoid em dashes. Keep
  the README's title and two-paragraph intro as they are.
- Changelog entries describe what a player would notice, not internals.
