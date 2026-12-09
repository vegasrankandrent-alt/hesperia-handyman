# Hesperia Handyman

Static, SEO-ready site for www.hesperiahandyman.com (Hesperia, CA).

- Edit copy, services and cities in `hh/content.py`; layout in `hh/build.py`.
- Build: `python3 hh/build.py --prod` (output in `hh/docs/`). Without `--prod` you get a noindex staging build.

## Hosting
- **Cloudflare Pages** (main site, `www`): build command `python3 hh/build.py --prod`, output directory `hh/docs`. `functions/_middleware.js` 301-redirects the bare domain to `www`.
- **GitHub Pages** (backup, bare domain): `.github/workflows/pages.yml` builds the same site with a `CNAME` of `hesperiahandyman.com` and forwards visitors to `www`.

## DNS (Namecheap)
- `CNAME  www  -> hesperia-handyman.pages.dev`
- `A  @  -> 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153` (GitHub Pages)

## Quote form
Uses Web3Forms. Set `FORM_KEY` in `hh/content.py` to the access key for the site's email, then push.
