# LinkedIn — розділ Projects

**Назва:** Content Factory — автоматизована мережа Telegram-каналів
**Період:** 2026, ~5 місяців
**Навички:** n8n · Python · LLM / Prompt Engineering · Telegram Bot API · Docker · Cloudflare · Automation

**Опис (EN):**
Designed and ran an automation platform for a client's network of 7 Telegram channels
(news, recipes, deals, AliExpress finds, driving tests, relocation, fun facts).
n8n pipelines collected content from RSS, TikTok and deal feeds, rewrote it with LLMs
(GPT, Grok experiments), found images via SerpAPI and published via the Telegram Bot API —
up to 3 pipelines per channel for different post types. Python bots handled an admin panel
and mirror channels for ads and join requests. Infra: cloud VM, nginx, Cloudflare Tunnel,
VPN-only admin access, secrets in a password manager. Largest channels reached 34K and 14.5K subscribers.

**Опис (UA):**
Спроєктував і запустив платформу автоматизації для мережі з 7 Telegram-каналів клієнта
(новини, рецепти, знижки, знахідки з AliExpress, ПДР, переїзд, цікаві факти).
Пайплайни n8n збирали контент з RSS, TikTok і стрічок акцій, переписували його LLM
(GPT, тести Grok), підбирали зображення через SerpAPI і публікували через Telegram Bot API —
до 3 пайплайнів на канал для різних типів постів. Python-боти — адмінка й дзеркала каналів
для реклами та заявок. Інфраструктура: хмарна VM, nginx, Cloudflare Tunnel, доступ адміна лише через VPN,
секрети в менеджері паролів. Найбільші канали — 34K і 14.5K підписників.

# Пост (варіант)

Кілька місяців тому я передав клієнту проєкт, яким пишаюсь: «контент-фабрику» на 7 Telegram-каналів.

Що всередині:
🔹 n8n — до 3 пайплайнів на канал: джерело → LLM → картинка → публікація
🔹 джерела: RSS, TikTok-рецепти, стрічки акцій
🔹 LLM: GPT різних моделей, експерименти з Grok і n8n Nod
🔹 SerpAPI для зображень, Python-боти для адмінки й дзеркал
🔹 VM + nginx + Cloudflare Tunnel, доступ лише через VPN

Головний урок: робіть пайплайн на *тип посту*, а не на канал, — і завжди ставте дедуплікацію перед LLM.

Опис архітектури: github.com/kyrylohn/content-factory

#automation #n8n #AI #Telegram #LLM
