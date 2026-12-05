# LLM-Powered Data Dictionary Builder

A containerized prototype for automating metadata generation from CSV files. It uses Streamlit and an LLM accessed through [OpenRouter](https://openrouter.ai/) to propose column descriptions, naming improvements, and potential data quality concerns. The goal is to reduce documentation toil while keeping generated metadata subject to human review.

![App Screenshot](sample_data/Output_screenshot.png)

---

## Features
- **Upload a CSV** and preview the data instantly  
- AI-generated:
  - Column descriptions  
  - Suggested better names  
  - Data quality concerns  
- Uses OpenRouter for model access  
- Runs **completely in Docker** — no local Python setup needed  
- Output can be copied as Markdown

---

## Tech Stack
- [Python 3.10 Slim](https://hub.docker.com/_/python)
- [Streamlit](https://streamlit.io/)
- [Pandas](https://pandas.pydata.org/)
- [OpenRouter API](https://openrouter.ai/)
- [Docker](https://www.docker.com/)

---

## Installation & Usage

### 1. Clone the repo
```bash
git clone https://github.com/melissa-nicholas/llm-data-dictionary.git
cd llm-data-dictionary
```

### 2. Set up your API key
1. Create a free [OpenRouter account](https://openrouter.ai/)
2. Get your API key from **Settings → API Keys**
3. Create a `.env` file in the project root:
```env
OPENROUTER_API_KEY=sk-xxxxxx
```

### 3. Build the Docker image
```bash
docker build -t llm-data-dict .
```

### 4. Run the app
```bash
docker run --rm -p 8501:8501 --env-file .env llm-data-dict
```
Then open: [http://localhost:8501](http://localhost:8501)

---

## Project Structure
```
.
├── app.py                # Streamlit app
├── requirements.txt      # Python dependencies
├── Dockerfile            # Docker image definition
├── .env.example          # Example environment file
├── .dockerignore         # Ignore files for Docker build
└── README.md             # This file
```

---

## Example Output
*(Model: mistralai/mistral-7b-instruct via OpenRouter)*

```markdown
| Column Name | Suggested Name | Description | Data Quality Concerns |
|-------------|----------------|-------------|------------------------|
| age         | customer_age   | Age of the customer in years | Missing values for 5% of rows |
| signup_dt   | signup_date    | Date when the user signed up | Some future dates detected |
```

---

## Development (optional local run)
If you prefer not to use Docker:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

---

## License
[MIT License](LICENSE)

---

## Architecture

```mermaid
flowchart LR
    A[CSV upload] --> B[Local pandas profiling]
    B --> C[Column names and aggregate counts]
    C --> D{User approval}
    D -->|Approved| E[OpenRouter LLM]
    E --> F[Draft dictionary]
    F --> G[Human review]
```

## Design considerations

Python computes inferred types, row counts, null counts and distinct non-null counts locally. Only these profiles and column names are sent to OpenRouter after explicit approval; raw cell values are not sent. Column names and aggregate counts can still be sensitive. Generated descriptions and quality concerns are suggestions, not verified facts. Review them against source definitions and deterministic data checks before publishing. Use non-sensitive sample data unless external model processing has been explicitly approved.

## Future Ideas
- Export generated dictionary to CSV/Excel
- Support multiple file uploads
- Add embeddings-based column matching
- Deploy to Streamlit Cloud / Hugging Face Spaces

---

**Melissa Nicholas**  
Senior Analytics Engineer | Applied Statistician | Data Nerd & Systems Thinker  
[Connect on LinkedIn](https://www.linkedin.com/in/melissa-c-nicholas/)
