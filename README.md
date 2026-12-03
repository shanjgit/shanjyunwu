# Shan-Jyun Wu — CV site

A CV and homepage built with Jekyll, served via GitHub Pages.

## Structure

* `_pages/cv.md` — the CV content, served at `/`.
* `_pages/homepage.md` — blank landing page, served at `/homepage/`.
* `_config.yml` — site + author metadata (name, bio, links shown in the shared sidebar).
* `_data/navigation.yml` — top nav linking Home and CV.
* `images/profile.jpg` — profile photo shown in the sidebar.
* `_layouts/`, `_includes/`, `_sass/`, `assets/` — vendored theme (unmodified).
* `scripts/build_cv.py` — generates `CV.pdf` (ReportLab). Install dependencies with
  `pip install -r scripts/requirements.txt`, then run `python3 scripts/build_cv.py` after
  editing its content to regenerate the PDF; keep it in sync with `_pages/cv.md`.

## Attribution

Theme vendored from [ktliao/ktliao.github.io](https://github.com/ktliao/ktliao.github.io)
(generated from the [AcademicPages](https://github.com/academicpages/academicpages.github.io)
template, itself built on [Minimal Mistakes](https://github.com/mmistakes/minimal-mistakes)
by Michael Rose), MIT licensed — see `LICENSE`. All personal content has been replaced;
only the Jekyll theme/layout code was reused.
