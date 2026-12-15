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

## Publishing

GitHub Pages publishes changes pushed to `main`. No local build is required. After deployment, check the [live site](https://pauloclins.com/) and any updated links.

`CNAME` sets the custom domain. `robots.txt` points crawlers to the [sitemap](https://pauloclins.com/sitemap.xml).

## Credits

The original layout was adapted from [Plain Academic](https://github.com/mavroudisv/plain-academic).
