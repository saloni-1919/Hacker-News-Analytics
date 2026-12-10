# Hacker News Analytics — Upgrade

Independent technology news analytics built on the original team's Python scraping and statistical analysis project. This add-on does not replace or claim sole authorship of the original project. Preserve its existing README, contributor credits, source, data, graphics and license notices.

## Features
Python API collection, optional paginated HTML scraping, retries and timeouts, deduplication, missing-value handling, CSV/Excel/JSON exports, interactive static dashboard, search, score filters, sorting, summary statistics, distribution, domain frequency and scatter plots. No account, server or API key required.

## Run
From the repository root (Python 3.10+):

```powershell
python -m pip install -r requirements-hn.txt
python -m unittest discover -s tests -p 'test_hn_upgrade.py'
python -m hn_upgrade.pipeline
python -m http.server 8000 --directory docs
```

Open http://localhost:8000/. Optional HTML collection: `python -m hn_upgrade.pipeline --source html --pages 2`. Respect source terms and robots guidance. API collection is the default. The initial JSON snapshot is empty, not invented data. The first successful collection produces all three exports. Failed collection leaves the previous snapshot intact. Scores and comments describe a snapshot of top stories, not a representative sample of all news. Missing observations are excluded from corresponding statistics.

## Deploy
Extract the add-on into the existing cloned repository, preserving original files. Review collisions before overwriting. Merge this documentation into the original README if desired. Enable GitHub Pages > GitHub Actions; enable workflow write permissions if needed. Push to main, then run Technology News Analytics from Actions. The workflow collects once daily and commits successful snapshots to main; a failed collection deploys the existing snapshot. Branch protection or fork settings may block writes/schedules; review Actions logs. The dashboard uses relative URLs so repository renaming is optional. No backend is deployed. GitHub Pages and Actions limits apply.

## Attribution
Original project: https://github.com/saloni-1919/Web-Scrapping-Hacker-news-project — retain original team attribution. Data: https://github.com/HackerNews/API and https://news.ycombinator.com/. Independent project, not affiliated with Hacker News or Y Combinator. No third-party article bodies or user profiles collected. Original files are not bundled because cloning was unavailable in the build environment.
