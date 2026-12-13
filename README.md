# Akshaya R · AI & Data Science

Static HTML, CSS and JavaScript portfolio. The website entry point is index.html at the repository root. Run `python -m http.server 8000` here and visit http://localhost:8000/.

## Publishing

GitHub Pages can serve the main branch and / (root). The expected address is https://akshaya2720.github.io/Portfolio/ after Pages is enabled.

## Editing

Edit data/projects.json, data/profile.json, data/notes.json, data/achievements.json or data/repositories.json. Run `python build.py` from the root to regenerate HTML and `python check.py` to verify internal links. Regeneration overwrites direct HTML edits. Project IDs control the Canvas illustrations in js/projects.js. The first six projects appear on the homepage and the first 16 have full case studies. The file projects.txt seeds the project list only when data/projects.json is absent.

The gallery includes project outputs from PARKXPLORE and handwritten-digit-recognition-cnn. The contact form opens the visitor's email app. The downloadable résumé omits the phone number. Manrope is distributed under its OFL license. GSAP and ScrollTrigger retain their license headers.
