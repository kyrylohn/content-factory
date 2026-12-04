#!/usr/bin/env python3
"""Generates architecture.svg for the content factory case study (icons embedded as data URIs)."""
import base64, pathlib

D = pathlib.Path(__file__).parent
W, H = 1600, 1020
BG, CARD, LINE, TXT, SUB = "#0d1117", "#161b22", "#30363d", "#e6edf3", "#8b949e"
ACC = {"pub": "#f38020", "adm": "#f0605d", "int": "#58a6ff", "dat": "#3fb950", "obs": "#a371f7", "exp": "#d29922"}
DARK = {"docker", "vaultwarden", "openai", "github", "grok", "anthropic", "tiktok", "ollama"}
out = []; a = out.append


def icon(n):
    for ext, mime in (("svg", "image/svg+xml"), ("png", "image/png")):
        p = D / "icons" / f"{n}.{ext}"
        if p.exists():
            return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()
    raise FileNotFoundError(n)


def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;")


def text(x, y, s, size=15, color=TXT, weight=400, anchor="start"):
    a(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{esc(s)}</text>')


def box(x, y, w, h, stroke=LINE, fill=CARD, r=14, dash=None, sw=1.5):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')


def put_icon(n, x, y, s):
    if n in DARK:
        a(f'<rect x="{x - 3}" y="{y - 3}" width="{s + 6}" height="{s + 6}" rx="{s / 4}" fill="#e6edf3"/>')
    a(f'<image href="{icon(n)}" x="{x}" y="{y}" width="{s}" height="{s}"/>')


def node(x, y, w, h, ico, title, sub=None, sub2=None, accent=LINE, isz=40):
    box(x, y, w, h, stroke=accent)
    icons = ico if isinstance(ico, list) else [ico]
    ix, iy = x + 16, y + (h - isz) / 2
    if icons[0] == "terminal":
        terminal(ix, iy, isz)
    else:
        put_icon(icons[0], ix, iy, isz)
    if len(icons) > 1:
        bx, by = ix + isz - 12, iy + isz - 12
        a(f'<circle cx="{bx + 10}" cy="{by + 10}" r="13" fill="{CARD}" stroke="{LINE}"/>')
        a(f'<image href="{icon(icons[1])}" x="{bx}" y="{by}" width="20" height="20"/>')
    tx = x + 16 + isz + 18
    lines = [l for l in (sub, sub2) if l]
    ty = y + h / 2 - len(lines) * 9 + 5
    text(tx, ty, title, 16.5, TXT, 600)
    for i, l in enumerate(lines):
        text(tx, ty + 20 + i * 18, l, 13, SUB)


def terminal(x, y, s):
    a(f'<g transform="translate({x},{y}) scale({s / 44})" fill="none" stroke="{TXT}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
      '<rect x="3" y="6" width="38" height="32" rx="5"/><path d="M11 17l6 5-6 5M21 29h10"/></g>')


def glyph(x, y, kind, color):
    g = f'<g transform="translate({x},{y})" fill="none" stroke="{color}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
    if kind == "globe":
        g += '<circle cx="22" cy="22" r="18"/><ellipse cx="22" cy="22" rx="8" ry="18"/><path d="M4 22h36M7 12h30M7 32h30"/>'
    elif kind == "rss":
        g += '<path d="M8 8a28 28 0 0 1 28 28M8 18a18 18 0 0 1 18 18"/><circle cx="10" cy="34" r="3"/>'
    elif kind == "search":
        g += '<circle cx="19" cy="19" r="12"/><path d="M28 28l10 10"/><path d="M13 22l4-5 4 4 3-3"/>'
    elif kind == "tag":
        g += '<path d="M6 6h16l16 16-16 16L6 22z"/><circle cx="14" cy="14" r="3"/>'
    elif kind == "phone":
        g += '<rect x="11" y="3" width="22" height="38" rx="4"/><path d="M19 36h6"/><path d="M22 12l6 3v5c0 4-3 7-6 8-3-1-6-4-6-8v-5z"/>'
    elif kind == "box":
        g += '<path d="M6 13l16-8 16 8v18l-16 8-16-8z"/><path d="M6 13l16 8 16-8M22 21v18"/>'
    else:
        g += '<rect x="7" y="8" width="30" height="21" rx="2"/><path d="M2 36h40l-4-7H6z"/>'
    a(g + "</g>")


def client(x, y, kind, title, sub, color):
    box(x, y, 220, 92, stroke=color)
    glyph(x + 16, y + 24, kind, color)
    text(x + 76, y + 42, title, 16.5, TXT, 600)
    text(x + 76, y + 63, sub, 13, SUB)


def arrow(d, color, label=None, lx=0, ly=0, dash=None):
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    a(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2.5" marker-end="url(#m-{color[1:]})"{ds}/>')
    if label:
        w = len(label) * 7.4 + 12
        a(f'<rect x="{lx - w / 2}" y="{ly - 14}" width="{w}" height="19" rx="5" fill="{BG}"/>')
        text(lx, ly, label, 12.5, color, 600, "middle")




def gnode(x, y, w, h, kind, title, sub=None, sub2=None, accent=LINE):
    box(x, y, w, h, stroke=accent)
    glyph(x + 14, y + (h - 44) / 2, kind, accent if accent != LINE else TXT)
    lines = [l for l in (sub, sub2) if l]
    tx, ty = x + 16 + 40 + 18, y + h / 2 - len(lines) * 9 + 5
    text(tx, ty, title, 16.5, TXT, 600)
    for i, l in enumerate(lines):
        text(tx, ty + 20 + i * 18, l, 13, SUB)


a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
  'font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Inter, Helvetica, Arial, sans-serif">')
a("<defs>" + "".join(
    f'<marker id="m-{c[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
    f'<path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for c in set(ACC.values())) + "</defs>")
a(f'<rect width="{W}" height="{H}" rx="20" fill="{BG}"/>')

text(40, 60, "Content Factory", 32, TXT, 700)
text(296, 60, "· target architecture (sanitized)", 19, SUB)
for i, (c, l) in enumerate([(ACC["pub"], "content flow"), (ACC["adm"], "operator access"),
                            (ACC["dat"], "state"), (ACC["obs"], "observability")]):
    x = 900 + i * 165
    a(f'<rect x="{x}" y="46" width="14" height="14" rx="3" fill="{c}"/>')
    text(x + 22, 58, l, 13, SUB)

# Sources
text(40, 128, "SOURCES", 13, SUB, 700)
gnode(40, 150, 250, 96, "rss", "RSS feeds", "news sites · blogs", accent=ACC["pub"])
node(40, 262, 250, 96, "tiktok", "TikTok channels", "short recipe videos", accent=ACC["pub"])
gnode(40, 374, 250, 96, "tag", "Deal feeds", "affiliate APIs · promo", "catalogs", accent=ACC["pub"])
gnode(40, 486, 250, 96, "search", "SerpAPI", "image search", accent=ACC["pub"])
for y in (198, 310, 422, 534):
    a(f'<path d="M290 {y} H312" fill="none" stroke="{ACC["pub"]}" stroke-width="2.5"/>')
a(f'<path d="M312 198 V534" fill="none" stroke="{ACC["pub"]}" stroke-width="2.5"/>')
arrow("M312 248 H350", ACC["pub"])

# VM
box(330, 100, 920, 700, stroke="#484f58", fill="#0f141a", r=20, sw=2)
put_icon("docker", 352, 116, 30)
text(392, 138, "Cloud VM · Docker Compose", 18.5, TXT, 700)
text(668, 138, "provisioned by Terraform + Ansible · no inbound ports", 13.5, SUB)
c1, c2, c3, nw, nh = 354, 650, 946, 280, 96
text(c1, 188, "ORCHESTRATION", 12.5, ACC["int"], 700)
node(c1, 200, nw, nh, "n8n", "n8n main", "schedules · webhooks · UI", accent=LINE)
node(c2, 200, nw, nh, "n8n", "n8n workers ×N", "queue mode", "1 workflow per post type", accent=LINE)
node(c3, 200, nw, nh, "redis", "Redis", "job queue", accent=ACC["dat"])
text(c1, 330, "GENERATION & MEDIA", 12.5, ACC["int"], 700)
node(c1, 342, nw, nh, ["openai", "anthropic"], "LLM gateway", "router + fallback", "versioned prompts · cost/post", accent=LINE)
node(c2, 342, nw, nh, "python", "Media step", "video download · image", "resize · watermark", accent=LINE)
node(c3, 342, nw, nh, "postgresql", "PostgreSQL", "n8n DB · post history", "dedupe by URL + hash", accent=ACC["dat"])
text(c1, 472, "PUBLISHING & BOTS", 12.5, ACC["int"], 700)
node(c1, 484, nw, nh, "python", "Admin bot", "approve · edit · skip", "mirrors · join requests", accent=ACC["adm"])
node(c2, 484, nw, nh, "telegram", "Publisher", "Bot API · rate limits", "retries · scheduled slots", accent=LINE)
node(c3, 484, nw, nh, "nginx", "nginx", "internal reverse proxy", "n8n · Grafana · admin UI", accent=ACC["adm"])
text(c1, 618, "OBSERVABILITY", 12.5, ACC["obs"], 700)
node(c1, 630, 872, 90, ["grafana", "prometheus"], "Prometheus · Grafana · Uptime Kuma",
     "failed runs · publish errors · LLM spend per channel → alerts to the operator in Telegram", accent=ACC["obs"])
text(c1, 760, "One stack, one VM: easy to hand over. Workers scale horizontally if a channel grows.", 13, SUB)

arrow("M634 248 H646", ACC["pub"])
arrow("M930 248 H942", ACC["dat"])
arrow("M790 296 V338", ACC["pub"])
arrow("M646 390 H638", ACC["pub"], dash=None)
arrow("M930 390 H942", ACC["dat"])
arrow("M790 438 V480", ACC["pub"])
arrow("M790 580 V600 H1257 Q1265 600 1265 588 V210 Q1265 198 1273 198 H1276", ACC["pub"], "publish", 1040, 604)
arrow("M1265 310 H1276", ACC["pub"])

# Telegram + operator
text(1280, 128, "TELEGRAM", 13, SUB, 700)
node(1280, 150, 280, 96, "telegram", "7+ channels", "news · recipes · deals", "up to 3 post types each", accent=ACC["pub"])
node(1280, 262, 280, 96, "telegram", "Mirror channels", "ad placements", "join requests", accent=ACC["pub"])
text(1280, 420, "OPERATOR", 13, SUB, 700)
client(1280, 440, "laptop", "Operator", "approves in admin bot", ACC["adm"])
node(1280, 600, 280, 96, "cloudflare", "Cloudflare", "Tunnel + Access (SSO)", "replaces VPN for admin UIs", accent=ACC["adm"])
arrow("M1390 532 V596", ACC["adm"])
arrow("M1280 660 H1268 Q1258 660 1258 648 V544 Q1258 532 1246 532 H1230", ACC["adm"])

# Outside
text(40, 850, "OUTSIDE THE VM", 13, SUB, 700)
node(40, 868, 290, 100, "github", "GitHub", "workflow JSON · prompts", "IaC · CI lint + deploy", accent=LINE)
node(346, 868, 290, 100, "vaultwarden", "Secret store", "bot tokens · API keys", "injected at deploy", accent=LINE)
gnode(652, 868, 290, 100, "box", "Backups", "nightly Postgres dump", "+ volumes → object storage", accent=ACC["dat"])
gnode(958, 868, 290, 100, "phone", "Pixel + GrapheneOS", "profile + number per bot", "isolated bot accounts", accent=ACC["adm"])
box(1264, 868, 296, 100, stroke=ACC["exp"], fill="#16120b", dash="6 5")
put_icon("grok", 1280, 884, 30)
put_icon("ollama", 1280, 926, 30)
text(1326, 894, "EXPERIMENTS", 12.5, ACC["exp"], 700)
for i, l in enumerate(["Grok for news tone", "local models via Ollama", "agentic steps (n8n Nod)"]):
    text(1326, 916 + i * 18, l, 13, SUB)

text(W - 40, H - 12, "Sanitized: client, channel names and hosts removed", 12, "#6e7681", 400, "end")
a("</svg>")
(D / "architecture.svg").write_text("\n".join(out), encoding="utf-8")
print("ok")
