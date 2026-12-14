# Last30Days

The engine writes raw Markdown to briefs/ and archives finished briefs in briefs/finished/. The built-in library uses this layout to match raw and finished briefs.

Run the engine from the repository root with LAST30DAYS_CONFIG_DIR set to the absolute path of .config/last30days. On a fresh checkout, copy .config/last30days/.env.example to .config/last30days/.env. Provider keys can go in the ignored local file or in the process environment. Some sources also need a CLI, an individually authorized browser session, or a target such as a Telegram channel.
