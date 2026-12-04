# Content Factory: automated Telegram media network

<p align="center"><img src="docs/architecture.png" alt="Architecture: RSS, TikTok, deal feeds and SerpAPI feed n8n on a single Docker VM; n8n workers call an LLM gateway and a media step, store history in PostgreSQL and publish to Telegram channels and mirrors; an admin bot handles approvals; Cloudflare Tunnel and Access protect the admin UIs; Prometheus, Grafana and Uptime Kuma alert the operator" width="100%"></p>

A sanitized write-up of a content automation platform I designed and ran as a freelance project
(2026, about 5 months, handed over on completion). The client, channel names, hosts and credentials
are not published. The diagram shows the **target architecture**: how I would build the platform today.
The production version was a simpler single-VM setup; the section
[How I'd build it today](#how-id-build-it-today) lists what changed.

**My role:** sole engineer. Architecture, n8n workflows, prompts, Python bots, infrastructure and day-to-day operation.

## Results

- A network of **7+ Telegram channels plus mirror channels** in different niches: news, recipes,
  deals and cashback, marketplace finds, driving-test practice, relocation, fun facts.
- **50K+ subscribers** across the network; the largest channels grew to tens of thousands.
- **Up to 3 independent pipelines per channel**, one for each post type (product card, video recipe,
  news digest and so on). About 15–20 workflows in total.
- Posting ran on autopilot. The operator only reviewed, edited or skipped posts.

## Architecture

### Ingestion

- **RSS feeds** for news and topical channels.
- **TikTok channels** as the source of short recipe videos: the video is downloaded and reposted with a new caption.
- **Deal feeds**: affiliate APIs and promo catalogs for the deals and marketplace channels.
- **SerpAPI** finds an image when the source has none.

### Orchestration: n8n

- **One workflow per post type**, not per channel. A channel is just configuration
  (schedule, tone, template, target chat), so a new channel takes minutes.
- n8n in **queue mode**: the main instance handles schedules, webhooks and the UI; workers pull jobs from **Redis**.
- Every run follows the same steps: trigger → collect → filter and dedupe → generate → media → publish.

### Generation: LLM gateway

- All model calls go through one gateway step: provider routing, fallback to a second provider on errors,
  and token cost logged per post and per channel.
- Prompts and post templates are **versioned in git**: tone, length limits, emoji rules, call-to-action and banned phrases.
- Output is checked before publishing: length, language (Ukrainian), no leftover source watermarks or links.

### Media

- A Python step downloads videos, resizes images and adds the channel watermark.
- Media are cached on disk and removed after publishing.

### State: PostgreSQL

- One PostgreSQL instance holds the n8n database and the post history.
- **Dedupe** by source URL and content hash, so the same story is never posted twice, even across channels.
- Post history feeds simple analytics: posts per channel, failures, LLM spend.

### Publishing

- Telegram **Bot API** with per-chat rate limits, retries and fixed posting slots.
- **Mirror channels** carry ad placements and collect join requests, so the main channels stay clean.

### Admin bot

- A small Python bot is the operator's control panel inside Telegram: approve, edit or skip a queued post,
  see failed runs, manage mirrors and join requests.
- Human-in-the-loop is optional per post type: news can require approval, recipes go straight out.

### Edge and access

- The VM has **no inbound ports**. A **Cloudflare Tunnel** exposes only nginx.
- **Cloudflare Access** (SSO) protects the n8n, Grafana and admin UIs. It replaces the VPN the first version used.
- nginx routes internal services and adds basic hardening headers.

### Secrets and devices

- Bot tokens and API keys live in a **secret store** and are injected at deploy time. Nothing sensitive is kept in workflow JSON.
- **Every bot had its own phone number and its own set of Telegram accounts** to work with.
  These accounts live on **Google Pixel phones running GrapheneOS**: each bot gets a separate
  user profile with its own SIM/eSIM, storage and network permissions, so accounts never share
  a device fingerprint or session, and losing one profile does not affect the others.
- GrapheneOS was chosen over stock Android for strict profile isolation, per-app network and sensor
  permissions, and no Google services in the bot profiles. Channel ownership stays on these phones,
  so a compromised laptop or server cannot take over the channels.

### Observability

- **Prometheus and Grafana**: failed runs, publish errors, queue depth and LLM spend per channel.
- **Uptime Kuma** checks n8n, the bots and the tunnel.
- Alerts go to the operator in Telegram.

### Backups

- Nightly PostgreSQL dump and Docker volumes copied to object storage.
- Workflows, prompts and infrastructure code are in git, so the whole stack can be rebuilt from scratch.

## How I'd build it today

The production version was built incrementally on one VM. These are the changes shown in the diagram:

- **Single n8n instance → queue mode with workers.** Long video downloads should not delay other channels.
- **Dedupe inside workflows → PostgreSQL post history.** One shared history works across channels and survives a restore.
- **One LLM provider → gateway with fallback and cost tracking.** A provider outage should not stop posting, and spend should be visible per channel.
- **Prompts inside nodes → prompts in git.** Changes get history and review.
- **VPN to the server → Cloudflare Access.** Identity-aware access is simpler to hand over than VPN profiles.
- **Manual setup → Terraform + Ansible + Compose.** A handover becomes one command instead of a document.
- **Logs only → metrics and alerts.** A failing pipeline is noticed before a channel goes quiet.

### Experiments

- **Grok** for news posts: a more direct tone, compared side by side with GPT.
- **Local models via Ollama** for cheap classification and filtering steps.
- **Agentic steps** (for example n8n Nod) to research a topic before writing a longer post.

## Repository contents

| Path | What it is |
|---|---|
| `docs/architecture.png` | the diagram above |
| `docs/architecture.svg` | the same diagram as SVG |
| `docs/gen.py` | script that generates the SVG (icons from [homarr-labs/dashboard-icons](https://github.com/homarr-labs/dashboard-icons)) |
| `docs/linkedin.md` | LinkedIn project description and post draft |

No configuration, workflows or credentials from the real system are published here.

## License

Text and diagram: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Script: MIT.
