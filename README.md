# Paulo Lins

[pauloclins.com](https://pauloclins.com/) is my academic website at Clemson University. It includes my research papers, CV, and contact information.

## Updating a paper

1. Put the PDF in `files/`. When replacing a draft, keep its filename so existing links continue to work.
2. Edit the paper’s entry in `index.html`. Check the title, coauthors, date, publication status, abstract, and PDF link. Match the filename’s capitalization exactly.
3. If the PDF URL changes, update `sitemap.xml`. Add a sitemap entry for each new paper.
4. Keep the JSON-LD in the head of `index.html` in sync with the paper’s title, author order, PDF URL, and publication details.
5. Open `index.html` in a browser, expand the abstract, and follow the PDF link.

## Design

`css/base.css` controls the layout and typography. `js/theme.js` selects a color theme based on the visitor’s local day of the week. Each theme has its own stylesheet in `css/`.

To preview a theme on any day, append its name to the URL, as in [the Coltrane preview](https://pauloclins.com/?theme=coltrane). With JavaScript disabled, the site uses Henderson.

Shared dimensions and the default left portrait grid live in `css/base.css`. Theme files own colors, type, photo effects and alternate header arrangements. Keep mobile defaults in the shared 36rem media query.

### Visual checks

Run from the repository root with Chrome, Python 3, Pillow and websocket-client installed. Set `CHROME` if Chrome is outside the default macOS location or the Linux PATH. Use the same machine, fonts and browser version for both runs.

```sh
python3 _tests/layout.py /tmp/site-before
# Make the CSS changes, then compare with the original screenshots.
python3 _tests/layout.py /tmp/site-after /tmp/site-before
```

The check captures every theme at 390, 768 and 1440 CSS pixels with all abstracts closed and open. It reports horizontal overflow and any changed pixels.

## Publishing

GitHub Pages publishes changes pushed to `main`. No local build is required. After deployment, check the [live site](https://pauloclins.com/) and any updated links.

`CNAME` sets the custom domain. `robots.txt` points crawlers to the [sitemap](https://pauloclins.com/sitemap.xml).

## Credits

The original layout was adapted from [Plain Academic](https://github.com/mavroudisv/plain-academic).

## Link checks

Run `python3 .github/check_links.py` from the repository root. GitHub Actions also runs this check on pushes to main, pull requests, and Mondays at 13:17 UTC. You can start it manually under Actions → Check website links.

The check covers homepage links and assets, weekly themes, sitemap entries, and the sitemap reference in robots.txt. External sites that require authentication, block the checker, or rate-limit requests (HTTP 401, 403, or 429) produce warnings for manual review.
