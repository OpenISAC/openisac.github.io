# OpenISAC website

Independent static website for OpenISAC in
<https://github.com/OpenISAC/openisac.github.io>, published at
<https://openisac.github.io/>.

The site includes OpenISAC Lab with the OpenISAC CSI and OpenISAC RIS workspaces.
These remain interface placeholders; no hardware is connected. Workshop and
teaching links continue to point to Yao Zheng’s academic website.

## Edit and preview

- Edit `index.html` for text, navigation, and the inline SVG illustrations.
- Edit `style.css` for layout and styling.
- Keep the local DM Sans font and its license together in `assets/`.

Preview the source without a generated update date:

```sh
python3 -m http.server 8000
```

Open <http://localhost:8000/>. The source does not contain a manually maintained
“Last updated” date.

## Build

Use Python 3.9 or newer and a Git checkout with full commit history. Commit changes
to the public site files before building:

```sh
python3 scripts/build_site.py
python3 -m http.server 8000 --directory _site
```

The build copies only `index.html`, `style.css`, and `assets/` to `_site/`. It adds
`article:modified_time` metadata and a visible “Last updated” footer from the latest
Git commit touching those public site files. The footer uses Hawaii Standard Time.
README and workflow changes do not advance the displayed date. Build time and file
modification time are never used. A shallow checkout, missing commit, or uncommitted
public site change stops the build rather than displaying an inaccurate date.

## GitHub Pages

In the repository’s **Settings → Pages**, use **GitHub Actions** as the source.
Push changes to `main` to deploy automatically, or run the **Deploy OpenISAC to
GitHub Pages** workflow manually.

The workflow checks out full history, builds the public files, uploads `_site/`,
and deploys through the `github-pages` environment. Repository documentation,
build scripts, Git data, and workflow files are not included in the Pages artifact.

If the organization or domain changes, update both the canonical link and
`og:url` in `index.html` before publishing. No custom domain is configured.

## Source and font

This standalone site was copied from the OpenISAC page in
<https://github.com/gustybear/gustybear.github.io>. Future edits here are independent
of the academic site. DM Sans is redistributed with its original SIL Open Font
License in `assets/dmsans-license.txt`.
