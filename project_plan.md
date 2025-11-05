# 📈 Real-Time Stock Predictor — Project Plan

**Team:**
- Nripesh — Data, Model, Pipeline, Streamlit
- Ayush — Testing, Documentation, Hugging Face Models, Deployment

---

## 🗂️ Kanban Board Tasks

| Status | Task Title | Description | Assignee |
|--------|-------------|--------------|-----------|
| 🟢 To Do | Setup Project Structure | Create folder structure (`src/`, `data/`, `tests/`, etc.) and initialize Git repo. | Nripesh |
| 🟢 To Do | Environment Setup | Add `requirements.txt`, `.gitignore`, `.env`, and `README.md`. | Ayush |
| 🟢 To Do | Create Config Module | Store API keys and constants in `src/config.py`. | Nripesh |
| 🟢 To Do | Data Fetcher Module | Build `data_fetcher.py` using yfinance, fetch stock data, save to `/data/raw/`. | Nripesh |
| 🟢 To Do | Data Fetcher Unit Tests | Write `tests/test_data_fetcher.py` to validate fetched data. | Ayush |
| 🟢 To Do | Data Visualization Notebook | Create `notebooks/data_exploration.ipynb` for price trends. | Ayush |
| 🟢 To Do | Preprocessing Module | Implement data cleaning and feature creation (MA, RSI, MACD) in `preprocess.py`. | Nripesh |
| 🟢 To Do | Feature Documentation | Write feature details in `docs/features.md`. | Ayush |
| 🟢 To Do | Baseline Model | Train RandomForest/LSTM and save to `/models/`. | Nripesh |
| 🟢 To Do | Hugging Face Model | Try transformer-based time-series model for comparison. | Ayush |
| 🟢 To Do | Model Evaluation Report | Plot predicted vs actual, calculate RMSE, accuracy. | Ayush |
| 🟢 To Do | Signal Generator | Add buy/sell signal logic in `signal_generator.py`. | Nripesh |
| 🟢 To Do | Signal Backtesting | Test signals on historical data, generate report. | Ayush |
| 🟢 To Do | Pipeline Integration | Combine modules into `pipeline.py`. | Nripesh |
| 🟢 To Do | CLI Runner | Add `main.py` to trigger pipeline with one command. | Ayush |
| 🟢 To Do | Streamlit Dashboard | Visualize signals and predictions live. | Nripesh |
| 🟢 To Do | Documentation | Add `CONTRIBUTING.md` and usage guide. | Ayush |
| 🟢 To Do | CI/CD Setup | Configure GitHub Actions for testing and auto-deploy. | Ayush |

---

## 📆 Timeline Overview

| Phase | Duration | Owner(s) | Focus |
|-------|-----------|-----------|--------|
| Phase 1 | Day 1–2 | Nripesh, Ayush | Repo setup, environment |
| Phase 2 | Day 3–5 | Nripesh, Ayush | Data fetching, validation |
| Phase 3 | Day 6–9 | Nripesh, Ayush | Preprocessing, features |
| Phase 4 | Day 10–15 | Nripesh, Ayush | Model development |
| Phase 5 | Day 16–18 | Nripesh, Ayush | Signal generation |
| Phase 6 | Day 19–21 | Nripesh, Ayush | Pipeline integration |
| Phase 7 | Day 22–30 | Nripesh, Ayush | Dashboard, CI/CD, Docs |

---