# Content Factory — automated Telegram media network

An automation platform that ran a network of **7 Telegram channels** for a client
(news, recipes, deals & cashback, AliExpress/Temu finds, driving-test practice,
relocation, fun facts). Built and operated over ~5 months; handed over to the client.

> This is a portfolio write-up. Client name, credentials and production workflows
> are intentionally not published; the architecture is described in general terms.

## Results

- 7 channels running on autopilot, each with **up to 3 independent pipelines**
  for different post types (e.g. product card, video recipe, digest)
- Largest channels: **34K** and **14.5K** subscribers; niche recipe channel **3.6K**
- Posting, image search and formatting fully automated — a human only reviewed
  and steered content

## Architecture

```mermaid
flowchart LR
    subgraph Sources
        RSS[RSS feeds]
        TT[TikTok channels<br/>recipe videos]
        AFF[Affiliate / deals feeds]
    end
    subgraph VM["Cloud VM (Docker)"]
        N8N[n8n<br/>scheduled workflows]
        LLM[LLM step<br/>GPT models · Grok tests]
        IMG[Image search<br/>SerpAPI]
        BOT[Python bots<br/>admin panel · mirrors · join requests]
        NGINX[nginx]
    end
    CF[Cloudflare Tunnel]
    TG[(7 Telegram channels<br/>+ mirror channels)]

    RSS --> N8N
    TT --> N8N
    AFF --> N8N
    N8N --> LLM --> N8N
    N8N --> IMG --> N8N
    N8N -->|Bot API| TG
    BOT --> TG
    NGINX --- N8N
    NGINX --- BOT
    CF --> NGINX
```

### Pipeline (one post type)

1. **Trigger** — cron schedule per channel / post type.
2. **Collect** — RSS item, scraped TikTok video (recipes) or deal feed entry.
3. **Filter & dedupe** — skip already-posted items, check topic fit.
4. **Generate** — LLM rewrites the source into a channel-specific post
   (tone, length, emoji, call-to-action, Ukrainian language).
5. **Media** — attach the source video, or find a matching image via SerpAPI.
6. **Publish** — Telegram Bot API (photo/video + caption + inline buttons).

### Supporting services

- **Python bots** — small admin panel for the operator, mirror channels used for
  ad placements and collecting join requests.
- **Infrastructure** — cloud VM, nginx reverse proxy, Cloudflare Tunnel
  (no inbound ports), admin access only over VPN.
- **Security & ops** — all API keys and accounts in a password manager;
  channel admin accounts isolated on dedicated hardened Android devices
  (GrapheneOS).

## Stack

`n8n` · `Python` · `Telegram Bot API` · `OpenAI GPT` · `xAI Grok` · `SerpAPI` ·
`Docker` · `nginx` · `Cloudflare Tunnel` · `OpenVPN` · `GrapheneOS`

## What I learned

- One workflow per *post type* (not per channel) keeps workflows small and reusable.
- LLM output needs guardrails: fixed post templates, length limits, banned phrases,
  and a dedupe step before publishing.
- Video-first content (recipes) grew organically much better than text digests.
- Experimented with Grok and n8n Nod as alternatives to GPT for cost and tone.
