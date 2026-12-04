# LinkedIn: Projects section

**Name:** Content Factory: automated Telegram media network
**Dates:** 2026, ~5 months (freelance)
**Skills:** GrapheneOS · n8n · Python · LLM / Prompt Engineering · Telegram Bot API · Docker · Cloudflare · Automation

**Description (EN):**
Designed and ran a content automation platform for a network of 7+ Telegram channels plus mirrors
(50K+ subscribers combined): news, recipes, deals, marketplace finds and more.
n8n pipelines collected content from RSS, TikTok and deal feeds, rewrote it with LLMs, found images
via SerpAPI and published through the Telegram Bot API, with up to 3 pipelines per channel for different post types.
A Python admin bot let the operator approve posts and manage mirror channels.
Infra: Docker on a cloud VM, nginx, Cloudflare Tunnel, secrets in a password manager; each bot had its own number and accounts, isolated in separate profiles on Pixel phones with GrapheneOS.
Write-up and architecture: github.com/kyrylohn/content-factory

**Опис (UA):**
Спроєктував і запустив платформу автоматизації контенту для мережі з 7+ Telegram-каналів і дзеркал
(разом 50K+ підписників): новини, рецепти, знижки, знахідки з маркетплейсів тощо.
Пайплайни n8n збирали контент з RSS, TikTok і стрічок акцій, переписували його LLM, підбирали зображення
через SerpAPI і публікували через Telegram Bot API: до 3 пайплайнів на канал для різних типів постів.
Python-бот-адмінка: модерація постів і керування дзеркалами.
Інфраструктура: Docker на хмарній VM, nginx, Cloudflare Tunnel, секрети в менеджері паролів; кожен бот мав окремий номер і акаунти, ізольовані в окремих профілях на Pixel з GrapheneOS.

# Post draft (UA)

Нещодавно завершив і передав проєкт, яким пишаюсь: «контент-фабрику» для мережі Telegram-каналів.

Цифри: 7+ каналів і дзеркала, 50K+ підписників, до 3 пайплайнів на канал, ~5 місяців у продакшні.

Як це працює:
🔹 n8n: джерело → фільтр і дедуплікація → LLM → картинка/відео → публікація
🔹 джерела: RSS, TikTok-рецепти, стрічки акцій; зображення через SerpAPI
🔹 бот-адмінка в Telegram: схвалити, відредагувати чи пропустити пост
🔹 Docker на VM, Cloudflare Tunnel, жодного відкритого порту
🔹 Pixel + GrapheneOS: окремий профіль, номер і акаунти для кожного бота

Що я зробив би інакше сьогодні (і описав у репо): n8n у queue mode, історія постів у Postgres,
LLM-шлюз з fallback і підрахунком вартості, промпти в git, Cloudflare Access замість VPN.

Головний урок: один workflow на *тип посту*, а не на канал, і дедуплікація до виклику LLM.

Схема й опис: github.com/kyrylohn/content-factory

#automation #n8n #AI #Telegram #LLM #DevOps
