# Tanaya Tipre — Portfolio

A static AI and machine learning portfolio with three project case studies. The site uses Python’s standard library at build time and runs without a backend.

## Local preview

From the repository root, use Python 3.9 or later.

```sh
python build.py
python preview.py
```

Open [the local preview](http://localhost:8000/) or open `dist/index.html` directly. The preview server also supports extensionless project URLs and the custom 404 page.

## Content and appearance

- Edit `content.json` to update the portfolio. Rebuild after each change.
- Each record in `certifications` has two optional fields. Put a WebP or AVIF badge inside `assets/badges/` and set `image` to its relative path. Set `verificationUrl` to the issuer's HTTPS verification address. Keep either value `null` to retain its placeholder.
- The light and dark palettes are in `assets/style.css`. The theme follows the system until the visitor chooses a preference. The build embeds `theme.js` in each page so the saved theme applies before rendering.
- Templates and diagrams live in `build.py`. Mobile navigation and optional animations live in `assets/main.js`. Font files and their licenses are in `assets/fonts/`.

## Cloudflare Pages build settings

Use the `main` branch of [tanayatipre/tanaya-portfolio](https://github.com/tanayatipre/tanaya-portfolio) with no framework preset. Run `python3 build.py` and publish only `dist`. The generated directory is excluded from Git.

The build derives canonical URLs, Open Graph URLs and the sitemap from the Cloudflare Pages hostname. For a custom domain, set `SITE_URL` to the production origin before building. The local default is `http://localhost:8000`.
