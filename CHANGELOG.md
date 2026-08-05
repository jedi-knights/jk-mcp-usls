# Changelog

## 0.1.0 (2026-08-05)

### Features

- initial USL Super League MCP server scaffold (c41af53)

### Bug Fixes

- rename remaining bare 'mls' references to package name (b767535)

## 0.1.0 (Unreleased)

Initial scaffold, adapted from `jk-mcp-mls` by dropping the two-conference
standings logic and retargeting the ESPN league slug to `usa.w.usl.1`.

### Features

- **espn:** eight ESPN-backed tools for USL Super League — `get_teams`, `get_team`, `get_scoreboard`, `get_roster`, `get_match_details`, `get_team_schedule`, `get_news`, `get_standings`.
- **standings:** single flat 8-team table ordered by points (the league does not use conferences).
- **analytics:** three derived tools — `get_strength_of_schedule`, `get_results_by_opponent_tier`, `get_adjusted_points_per_game`.
- **transport:** stdio (default) and streamable-http with optional JWKS bearer-token auth.
- **infrastructure:** retry + TTL-cache outbound adapters, OpenTelemetry hook (opt-in), inbound authorization port with pass-through and policy-service adapters, `/livez` / `/readyz` / `/health` probes.

### Deferred to a later release

- Opta-tier player leaderboards + team season aggregates — the league's own site gates all match data behind a licensed Opta widget subscription, so ESPN is the only clean JSON source at v1.
- Press-release feed from `gainbridgesuperleague.com/wp-json/wp/v2/sec_news`.
- Playoff bracket rendering.
