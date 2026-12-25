# Zhengyi Su — academic website

Static HTML and CSS with locally hosted Source Sans 3 and EB Garamond fonts.
Run `python3 -m http.server 8000 --bind 127.0.0.1` in the repository root for a local preview.
No site build is needed. JavaScript adds the theme switcher, figure viewer and article outlines.
Math notes load MathJax from jsDelivr.

Live site: https://leonsuzhengyi.github.io/

## GitHub Pages

1. Create a repository named `<your-username>.github.io` in your GitHub account.
2. Publish the repository contents, including the site scripts, `assets/`, `blog/`, and `.nojekyll`.
3. In **Settings → Pages**, choose **Deploy from a branch**, then **main / (root)** and save.
4. GitHub will show the live address `https://<your-username>.github.io/` after deployment completes.

Relative links also support deployment beneath a project path. No account name or domain is hard-coded.

## Editing

- `index.html`: profile, biography, news, and recent papers.
- `papers.html`: the complete papers list. Update both pages when changing a paper.
- `blog.html` lists the notes in `blog/`.
- `styles.css` controls typography, colors, layouts and the display of `assets/portrait.jpg`.
- `theme.js`, `figures.js` and `article-toc.js` enhance the static pages.

## Content provenance

`assets/local-cluster.svg` reproduces the left plot on slide 17 of the UESTC particle dynamics talk. It embeds the original plot and animates the five Euler trajectories and moving neighborhoods on the same nine-second loop.
`assets/cfg-mp-cat.jpg` and `assets/cfg-mp-robot.jpg` show rows 2 and 3 of Figure 13 from page 25 of the ICML manuscript. The columns retain the original CFG, CFG-MP and CFG-MP+ order.

The Stein reading note is maintained in `blog/singular-integrals-elliptic-estimates.md`.
After editing it, install `mistune` with `python3 -m pip install mistune` and run
`python3 scripts/build_stein_blog.py` to regenerate the matching HTML. The live
site still needs no build step; commit both the source and generated page.

The topology reading note is maintained in `blog/topology-before-distributions.md`.
Run `python3 scripts/build_topology_blog.py` to regenerate its HTML using the same
article layout, mathematical rendering, and nested outline as the Stein note.

Profile and publication status follow the supplied information. The particle dynamics paper is listed as a preprint.
