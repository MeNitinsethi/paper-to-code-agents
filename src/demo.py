
import os
from src.paper_to_code import parse_paper, write_package

PAPER = """# Tiny Attention for Sequence Classification

## Abstract
We propose a small transformer encoder with attention for classification.

## Method
The encoder uses embedding layers and attention. The output is
$y = softmax(W h + b)$ and training minimises cross-entropy loss:
$$L = -sum(y_true * log(y_pred))$$

## Experiments
We train on dataset TinyNews with learning rate = 0.001, batch size: 32,
epochs = 12, dropout of 0.1 and hidden size = 128. We report accuracy and f1.
"""

def main():
    parsed = parse_paper(PAPER)
    print("Title:", parsed["title"])
    print("Sections:", list(parsed["sections"]))
    print("Equations:", parsed["equations"])
    print("Hyperparameters:", parsed["hyperparameters"])
    print("Method keywords:", parsed["method_keywords"])
    print("Datasets:", parsed["datasets"], "| Metrics:", parsed["metrics"])
    outdir = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "output"))
    _, files = write_package(PAPER, outdir)
    print("Wrote:", ", ".join(files), "to output/")
    print("\nChecklist preview:\n" + "\n".join(files["experiment_checklist.md"].splitlines()[:8]))

if __name__ == "__main__":
    main()
