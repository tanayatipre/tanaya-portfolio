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
- Each certificate needs an `image` path under `assets/certificates/`. A `null` value for `verificationUrl` opens the image in the built-in viewer. An HTTPS verification URL opens the issuer’s page instead.
- Project images and campus photos live in `assets/images/`. Project titles open the corresponding GitHub repositories. The typing animation uses `subtitle` and respects reduced motion.
- The light and dark palettes are in `assets/style.css`. The default theme is dark. Visitors can switch themes and their browser remembers the choice. The build embeds `theme.js` in each page so the saved theme applies before rendering.
- Templates and diagrams live in `build.py`. Mobile navigation and optional animations live in `assets/main.js`. Font files and their licenses are in `assets/fonts/`.

## Artwork

The project images, campus photographs, original favicon and certificates were supplied by Tanaya. Certificate images include the verification information printed on the originals.

The Medium and HackerRank icons are from [Font Awesome Free](https://fontawesome.com/). The other icon files come from [Devicon](https://devicon.dev/), [Simple Icons](https://simpleicons.org/), [SVG Logos](https://github.com/gilbarbara/logos), [Apache Iceberg](https://iceberg.apache.org/), [ServiceNow](https://github.com/ServiceNow) and [Capgemini](https://www.capgemini.com/). Trademarks belong to their respective owners. The Devicon and Simple Icons license files are in `assets/icons/`.

## Cloudflare Pages build settings

Use the `main` branch of [tanayatipre/tanaya-portfolio](https://github.com/tanayatipre/tanaya-portfolio) with no framework preset. Run `python3 build.py` and publish only `dist`. The generated directory is excluded from Git.

The build derives canonical URLs, Open Graph URLs and the sitemap from the Cloudflare Pages hostname. For a custom domain, set `SITE_URL` to the production origin before building. The local default is `http://localhost:8000`.
