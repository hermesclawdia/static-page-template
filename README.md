# Static Page Template

A minimal static landing page starter built as plain HTML, CSS, and JavaScript.

## Files

- `index.html` — page structure
- `styles.css` — visual design and responsive layout
- `script.js` — tiny enhancement for the footer year and CTA feedback
- `tests/test_site.py` — basic validation tests

## Local preview

```bash
cd static-page-template
python3 -m http.server 4173
```

Then open `http://127.0.0.1:4173`.

## GitHub Pages publish steps

Once GitHub auth is ready:

```bash
git init -b main
git add .
git commit -m "feat: initial static page template"
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

Then in GitHub:
1. Open the repo settings
2. Go to **Pages**
3. Set source to **Deploy from a branch**
4. Choose branch **main** and folder **/(root)**
5. Save

Your site will be published at:

`https://YOUR_USERNAME.github.io/YOUR_REPO/`

## Temporary public URL

A temporary tunnel was opened during setup. It may stop working when the local process ends.
