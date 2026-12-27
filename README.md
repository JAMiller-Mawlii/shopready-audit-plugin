<p align="center"><img src="assets/banner.svg" alt="ShopReady Audit by Mawlii Digital" width="100%"></p>

# ShopReady Audit

ShopReady Audit by Mawlii Digital checks a public Shopify storefront's catalog, product details, store policies, and checkout signals, then returns a score and prioritized recommendations.

Web version: [https://shopready.mawlii.com/](https://shopready.mawlii.com/)

## Components

- `skills/shopready-audit/SKILL.md` explains how to run and interpret an audit.
- `skills/shopready-audit/audit.py` is a small Python 3 script using only the standard library. No packages need to be installed.

## Usage

Example request: "Use ShopReady to audit https://store.example.com."

From a checkout of this repository, run:

```bash
python3 skills/shopready-audit/audit.py https://store.example.com
```

The script prints JSON with the score, grade, category results, findings, and recommendations. The hosted audit reads public storefront pages and a sample of up to 20 products.

A separate local command-line auditor is available at [shopready-audit-cli](https://github.com/JAMiller-Mawlii/shopready-audit-cli). It is not bundled with or executed by this plugin.

## Network endpoints and credentials

- `POST https://shopready.mawlii.com/api/audit`: the only network request made by this plugin. It sends JSON `{"url": "<public store URL>"}`. ShopReady then reads that public storefront and returns the audit. The request is read-only and does not place an order or access Shopify admin.

This plugin contains **zero secrets** and requires **no credentials**. It does not read local files, environment variables, or tokens.

## Permissions

The plugin runs only when the user requests an audit or analysis. It installs no hooks, runs no install scripts, downloads no executable code, and collects no separate telemetry.

## Support

Maintained by J.A. Miller / Mawlii Digital. Contact: [contact@mawlii.com](mailto:contact@mawlii.com).

- Follow [@mawliidigital on X](https://x.com/mawliidigital)
- Subscribe on [YouTube](https://www.youtube.com/@mawliidigital?sub_confirmation=1)

## License

[MIT](LICENSE), copyright 2026 J.A. Miller / Mawlii Digital.
