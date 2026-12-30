# Paper to Code Agents

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MeNitinsethi/paper-to-code-agents/blob/main/notebook.ipynb)

## The story, in plain words

Reading a research paper and turning it into code is like translating a recipe written for chefs into steps a home cook can follow. This project reads a paper written in Markdown, pulls out the method keywords, the equations, and the exact numbers the authors used (learning rate, batch size, epochs), then writes a runnable code skeleton and a checklist so nothing important is forgotten.

## Why this is used

Most reproduction failures are not deep maths failures; they are missed details - a dropout value buried in a paragraph, a metric nobody reported. Extracting those details mechanically, with tests, makes reproduction faster and more honest.

## Where else it can be used

The same extractor fits literature reviews, model cards, internal research notes, and teaching: students see exactly which numbers in a paper become which lines in code. Point it at any Markdown paper summary you write.

## How Nitin can explain he worked on it

"I built a rule-based paper parser that extracts sections, equations, typed hyperparameters, datasets, and metrics, then generates a compiling, runnable model skeleton with the paper's equations as comments plus an experiment checklist. I chose transparent rules over a black box so every extracted value can be traced to a line in the paper."

## Architecture

```text
paper.md -> parse_paper (sections / equations / hyperparameters /
            method keywords / datasets / metrics)
         -> generate_code (dataclass Config + trainable skeleton)
         -> generate_checklist (Markdown experiment checklist)
```

Modules: `src/paper_to_code.py`, `src/demo.py`, `tests/`.

## Run it (offline, no paid APIs)

```bash
pip install -r requirements.txt
python -m src.demo
python -m unittest discover -s tests -v
```

Only the Python standard library and NumPy are used. No network, no API keys,
no external media or datasets are needed.

## Demo output (real run)

```text
Title: Tiny Attention for Sequence Classification
Sections: ['abstract', 'method', 'experiments']
Equations: ['L = -sum(y_true * log(y_pred))', 'y = softmax(W h + b)']
Hyperparameters: {'learning_rate': 0.001, 'batch_size': 32, 'epochs': 12, 'hidden_size': 128, 'dropout': 0.1}
Method keywords: ['transformer', 'attention', 'embedding', 'encoder', 'cross-entropy']
Datasets: ['TinyNews'] | Metrics: ['accuracy', 'f1']
Wrote: model_skeleton.py, experiment_checklist.md to output/

Checklist preview:
# Experiment checklist: Tiny Attention for Sequence Classification

## Before training
- [ ] Re-read the method section and list every assumption
- [ ] Confirm data licence and download source
- [ ] Prepare dataset: TinyNews (train/val/test split recorded)

## Hyperparameters found in the paper
```

## Notebook

Open `notebook.ipynb` for a summary and roadmap at the top, explained code
snippets, and a numbers/visualisation section you can run cell by cell.

## Inspiration credit

Inspired by the "30 AI Projects" list shared by Instagram @jaggs.hq, credited
here as a reference only. All code, text, and examples in this repository are
original work written for this project; no third-party code was copied.

## Licence note

Original educational project by Unwrapping AI.
