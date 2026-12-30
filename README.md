# LinkGuard — Phishing URL Detector

A machine learning portfolio project by **Dale Pereira**. LinkGuard analyzes the text of a URL using a seven-feature logistic regression model, without opening the URL or transmitting it to a scanning server.

## Use the website

Open the published GitHub Pages URL and paste a URL to analyze its estimated phishing risk. The site computes the model score entirely in the browser.

To run locally, open a terminal in this folder and run `python -m http.server 8000`. Visit http://localhost:8000 in your browser.

## Publish using GitHub Pages

Upload `index.html`, `model.json`, `README.md`, `train_model.py`, and `requirements.txt` to the root of a public GitHub repository. In repository Settings → Pages, choose Deploy from a branch, select main and /(root), then Save. The public URL is displayed when deployment completes.

## Machine learning approach

The original notebook used logistic regression and seven features: URL length, period count, suspicious keyword indicator, slash count, @ indicator, digit count, and an IP-like pattern indicator. The code reproduces the seven-feature experiment, using the original training keyword list and decision threshold (0.30).

- Dataset: 549,346 labeled URLs (provided by the project author).
- Training: 439,476 observations.
- Test: 109,870 observations; stratified 80:20 split, random seed 42.
- Test accuracy: 75.87%.
- Phishing precision: 60.97%.
- Phishing recall: 42.37%.
- Phishing F1: 50.0%.

Confusion matrix (rows actual, columns predicted; legitimate first, phishing second):

| Actual | Below threshold | Flagged |
|---|---:|---:|
| Legitimate | 70,102 | 8,483 |
| Phishing | 18,031 | 13,254 |

The retraining results closely reproduce the notebook's reported 76% accuracy and 42% recall; there is one additional false positive in this run, which may arise from software-version differences.

## Reproduce training

Install dependencies with `pip install -r requirements.txt`, then run:

```bash
python train_model.py phishing_site_urls.csv.zip
```

The dataset itself is deliberately not distributed with this repository. The original dataset must be supplied separately. The script exports model weights, intercept, feature order, threshold and evaluation statistics to model.json.

## Limitations

This is an educational portfolio project, not a security certification, URL reputation service, or a substitute for professional cybersecurity tools. The tested model missed many phishing URLs; low estimated risk does not establish safety. Performance may vary on new URLs, and the data is historical. It does not visit links, retrieve pages, check current reputation, or verify destinations.

The browser implementation uses the fitted logistic regression coefficients, independent of Python or Colab at runtime.
