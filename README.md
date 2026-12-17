# Machine Learning & Deep Learning

A structured collection of my Machine Learning, Deep Learning, Computer Vision and Reinforcement
Learning journey — implementations from scratch, assignments, notebooks, experiments and portfolio
projects.

## Contents

- **ML** — supervised learning, from-scratch implementations, assignments and projects
- **DL** — ANN, CNN, RNN, PyTorch tutorials and the Cats vs Dogs CNN project
- **OpenCV** — 26 computer-vision scripts (detection, tracking, filtering, video)
- **Reinforcement Learning** — Q-Learning and SARSA from scratch
- **Data & Web** — data collection/scraping, pandas notebooks, statistics, HTML basics

## Repository Structure

```text
ML-DL/
├── ML/                          # Machine Learning
│   ├── supervised_learning/     # Regression, KNN, trees, SVM, Naive Bayes + CLI tool & tests
│   ├── from_scratch/            # linear_reg.ipynb, logistic_reg.ipynb
│   └── projects/minor/          # Minor project
├── DL/                          # Deep Learning
│   ├── ANN/                     # ANN classification & regression
│   ├── CNN/                     # CNN for CIFAR-10
│   ├── Cats-Dogs-CNN/           # Full PyTorch project (has its own README)
│   ├── datasets/cifar10/        # CIFAR-10 batches
│   ├── tutorials/               # PyTorch starter code
│   ├── misc/                    # Scratch notebooks
│   ├── RNN_for_sentiment analysis.ipynb
│   ├── cnn-cat-and-dog-prediction.ipynb
│   └── digit_clasification(rnn_cnn).ipynb
├── open cv/                     # OpenCV computer-vision scripts
├── reinforcement learning/      # Q_Learning.ipynb, sarsa_implementatio.ipynb
├── data/                        # Pandas / dataset tutorials
├── data_collection/             # Web-scraping notebooks & scraped output
├── notebooks/                   # misc / projects / statistics
├── notes/                       # DSA practice notes
├── web/html/                    # HTML basics
├── geothermal-fault-detection_v2.ipynb
├── home_credit_final.ipynb
├── improvement_blocksv1 / v2.ipynb
└── README.md
```

## Highlights

| Area | Work |
|---|---|
| Supervised ML | Linear/Logistic/Lasso, KNN, Decision Trees, Random Forest, SVM, SVR, Naive Bayes |
| From Scratch | Linear & logistic regression implemented without libraries |
| Deep Learning | ANNs, CNN (CIFAR-10), RNN sentiment analysis, digit classification |
| Computer Vision | Face/eye detection, colour detection, Lucas-Kanade tracking, filters |
| Reinforcement Learning | Q-Learning and SARSA implementations |
| Tooling | `PyToolbox` CLI + unit tests (pytest), EDA reporter, web scraper |

### Cats vs Dogs CNN

A complete PyTorch image-classification project — **88.22% test accuracy**.
See [`DL/Cats-Dogs-CNN/README.md`](DL/Cats-Dogs-CNN/README.md) for the full write-up.

## Running the notebooks

```bash
# Clone
git clone https://github.com/krishbisen/ML-DL.git
cd ML-DL

# Create an environment and install what you need
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux

pip install numpy pandas matplotlib scikit-learn jupyter
pip install torch torchvision            # DL notebooks
pip install opencv-python                # OpenCV scripts
pip install requests beautifulsoup4      # scraping notebooks

jupyter notebook
```

### Tests (`ML/supervised_learning`)

```bash
cd "ML/supervised_learning"
pytest -v
```

### PyToolbox CLI

```bash
cd "ML/supervised_learning"
python cli.py --input input_image.jpg --output output_image.jpg --blur
```

## Data & large files

This repository tracks **code and notebooks only**. The following are intentionally
**ignored** via `.gitignore` to keep the repo lightweight:

- Video files (`*.avi`, `*.mp4`, `*.mov`, ...)
- Datasets and data files (`*.csv`, `*.zip`, `*.sqlite`, `*.parquet`, ...)
- Documents (`*.pdf`, `*.docx`, `*.pptx`, `*.xlsx`)
- Model weights (`*.pt`, `*.pth`, `*.onnx`, ...)
- Notebook checkpoints, `__pycache__`, `.virtual_documents`, editor and OS files

The CIFAR-10 batches under `DL/datasets/cifar10/` were committed before this policy and are kept
as-is. Everything else (e.g. `IMDB Dataset.csv`, PDFs, videos) must be supplied locally.

## Notes

This repository is primarily for learning, experimentation, assignments and portfolio projects.
Notebooks are kept in the order they were written, so some early files are exploratory and rough.

## Author

**Krish Bisen**
B.Tech — Automation & Robotics
Dr. D. Y. Patil Institute of Technology, Pimpri, Pune
