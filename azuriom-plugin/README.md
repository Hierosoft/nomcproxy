# Nomcproxy Docs (Azuriom plugin)

Syncs the `public/` Markdown tree from
[nomcproxy](https://github.com/Hierosoft/nomcproxy) into Azuriom core Pages.

## Install

1. Copy the `nomcproxy-docs` directory into your Azuriom `plugins/` folder.
2. Enable the plugin in the Azuriom admin panel.

That’s it. No environment variables, no cron, no setup script.

## Use

In the Azuriom admin sidebar you will see **Nomcproxy Docs**.

- **Update documentation from GitHub** — clones (first time) or pulls, then upserts every `public/**/*.md` into Pages. Relative Markdown links are rewritten to Azuriom page URLs.
- **Replace home page** — sets the Azuriom home message to the content of `index.md` (idempotent).
- **Add to home page** — appends a marked block containing the index content only if that marker is not already present.

The same sync is available from the CLI:

```bash
php artisan nomcproxy-docs:sync
php artisan nomcproxy-docs:sync --dry-run
```

## Security

The checkout lives only on the Azuriom host under `storage/app/`. No credentials are stored in the nomcproxy repository. The admin actions are protected by Azuriom’s normal admin middleware.
