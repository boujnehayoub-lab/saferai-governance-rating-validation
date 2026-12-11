# Rater reliability and update sensitivity in SaferAI's risk-governance ratings

Materials for the article *Rater reliability and update sensitivity in SaferAI's risk-governance ratings:
an independent validation using Google DeepMind's Frontier Safety Framework, v3.0 to v3.1*, by Dani Youcef.

Article: https://dailypurposeful.substack.com/p/rater-reliability-and-update-sensitivity

## What the study does

It takes the risk-governance part of SaferAI's rating of frontier safety frameworks and checks it on one
developer, Google DeepMind:

1. an independent re-scoring of Frontier Safety Framework v3.0, compared with SaferAI's scores;
2. a scoring of the updated v3.1, to see how much the score moves;
3. a mapping of the governance criteria to the EU General-Purpose AI Code of Practice;
4. sensitivity tests on the rating's weights, its treatment of missing evidence and its aggregation rule;
5. ten runs of a language model as an additional rater.

It is an exploratory study by one rater. Corrections are welcome: please open an issue.

## Contents

| Path | What it is |
|---|---|
| `scoring/scoring_workbook.xlsx` | Scores for v3.0 and v3.1 with evidence quotes, sources and reasons; the comparison with SaferAI; the rubric and the Code of Practice mapping |
| `scoring/scores_by_criterion.csv` | The three sets of scores in plain form (SaferAI v3.0, mine v3.0, mine v3.1) |
| `ai_judge/prompt.md` | The fixed prompt given to the model |
| `ai_judge/runs/` | The ten run outputs (score, quotation, source and reason for each criterion) |
| `ai_judge/scores_by_run_v3.0.csv` | The scores of the ten runs side by side |
| `code/agreement_and_judge.py` | Agreement statistics, totals, and the analysis of the ten runs |
| `code/sensitivity_tests.py` | Sensitivity tests, including the 20,000 random weightings |
| `code/governance_scores_input.json` | Input to the sensitivity tests: SaferAI's published governance scores for twelve developers, and my v3.0 scores for DeepMind |
| `code/sensitivity_tests_output.json` | Output of the sensitivity tests |
| `code/make_figures.py` | Draws the three figures from the data in this repository |
| `figures/` | The three figures and the eleven tables used in the article, as images |

## Reproducing the numbers

Python 3 is enough for the statistics. The figure script also needs matplotlib.

    python code/agreement_and_judge.py
    python code/sensitivity_tests.py code/governance_scores_input.json my_output.json
    python code/make_figures.py

The random seed of the sensitivity tests is fixed in the script, so the results are identical on every run.
In `governance_scores_input.json`, the developers are in this order: Anthropic, OpenAI, G42, Meta,
Google DeepMind, Microsoft, Amazon, xAI, NVIDIA, Magic, Naver, Cohere.

## The AI judge runs

Model: OpenAI GPT-6.2, Medium effort setting, in the ChatGPT desktop application, with memory and web
browsing off. Each run was a new conversation containing only the framework PDF and `ai_judge/prompt.md`.

## Sources

The framework documents are not copied here. They are available from Google DeepMind. The copies used
in this study were downloaded on 23 November 2026:

- Frontier Safety Framework v3.0 (22 September 2025):
  https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3.pdf
- Frontier Safety Framework v3.1 (17 April 2026), linked from:
  https://deepmind.google/blog/strengthening-our-frontier-safety-framework/

SaferAI's criteria and scores are taken from Stelling et al., *Evaluating AI Providers' Frontier Safety
Frameworks*, arXiv:2512.01166, https://arxiv.org/abs/2512.01166

## Scope

The study assesses the rating and the documents. It makes no claim about how safe any developer's
actual practices are.
