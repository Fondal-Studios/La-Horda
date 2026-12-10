# Independent launch — 16 October 2026 (retired)

> **Status (December 2026): retired.** The independent page and relay created on 16 October 2026 ran
> on the previous hosting provider, which has been shut down. They are no longer reachable and must
> not be used. The game's only server is the Fondal one, hosted on Fly.io:
> `https://fondalstudios.com/la-horda/red` (WebSocket `wss://fondalstudios.com/la-horda/red`).
> See `DESPLIEGUE_FONDAL.md` and `../ALFA_PASOS_DEL_DUENO.md`.

Historical note: the owner had authorized a separate page and relay because Fly access belonged to an
unavailable partner. Accounts and saves of that deployment were never migrated to Fondal.

Generic recipe (still valid for any independent deployment):

Static site: build `node tools/build-static.mjs`, publish `dist`, environment `GAME_RELAY_URL`
set to the relay's wss URL. The bundle only includes public game files.
Set `GAME_SITE_URL` to the actual static-site URL for canonical/social metadata.
`GIT_COMMIT` (optional) is recorded as `revision` in `dist/deployment.json`.

Relay: Node, build `npm ci --prefix server`, start `node server/relay.js`.
Use `REQUIRE_PERSISTENT_ACCOUNTS=1`, `PAYMENTS_PROVIDER=` and the exact static site's
origin in `ALLOWED_ORIGINS`. Rooms are available independently from account storage.
Until DATABASE_URL is configured, accounts return 503, health reports not ready, and
real-money purchases remain disabled. Never claim durable accounts based on a file store.

Existing operator CLI `server/recover-owner.js` creates NanoGM through database access.
Its password minimum remains 12 characters. Never put credentials in this file or the bundle.
Mercado Pago seller configuration and end-to-end purchase/refund remain separate gates.
