# LLM-Powered Data Dictionary Builder

A containerized prototype for automating metadata generation from CSV files. It uses Streamlit and an LLM accessed through [OpenRouter](https://openrouter.ai/) to propose column descriptions, naming improvements, alongside deterministic column profiles. The goal is to reduce documentation toil while keeping generated metadata subject to human review.



---

## Features
- **Upload a CSV** and preview the data instantly  
- AI-generated:
  - Column descriptions  
  - Suggested better names  
- Standalone local profiling: inferred types, row counts, null counts and distinct counts, with CSV export
- Bundled synthetic example; no API key needed for profiling  
- Uses OpenRouter for model access  
- Runs **completely in Docker** — no local Python setup needed  
- Validated JSON responses, persistent results and CSV export
- Configurable OpenRouter model ID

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

### 2. Optional: set up your API key for AI generation
1. Create a free [OpenRouter account](https://openrouter.ai/)
2. Get your API key from **Settings → API Keys**
3. Create a `.env` file in the project root:
```env
OPENROUTER_API_KEY=your_key_here
OPENROUTER_MODEL=your_model_id
```

### 3. Build the Docker image
```bash
docker build -t llm-data-dict .
```

### 4. Run the app
```bash
docker run --rm -p 127.0.0.1:8501:8501 --env-file .env llm-data-dict
```
For local profiling without credentials, run `docker run --rm -p 127.0.0.1:8501:8501 llm-data-dict` instead.

Then open: [http://localhost:8501](http://localhost:8501). Choose a model from the [OpenRouter catalog](https://openrouter.ai/models) that supports JSON mode (`response_format`). Model availability, pricing and capabilities vary. Upload a non-sensitive CSV or select the bundled example. Review or export the local profiles, then approve metadata sharing, and generate the dictionary.

---

## Project Structure
```
.
├── app.py                # Streamlit app
├── example_orders.csv    # Synthetic example dataset
├── dictionary.py         # Response validation
├── test_dictionary.py    # Unit tests
├── requirements.txt      # Python dependencies
├── Dockerfile            # Docker image definition
├── .env.example          # Example environment file
├── .dockerignore         # Ignore files for Docker build
└── README.md             # This file
```

---

## Application preview

![CSV preview and model settings](https://github.com/user-attachments/assets/1ef5485c-f33c-461c-bb4c-421b8a096fe2)

## Example Output

![Generated dictionary and CSV export](https://github.com/user-attachments/assets/1feca15f-5c4b-460b-9725-bcb6d371af35)

Example output from a live test using Gemini 2.5 Flash Lite (descriptions are hypotheses, counts are calculated locally):

| column | suggested_name | description | dtype | null_count | distinct_non_null |
|---|---|---|---|---:|---:|
| cust_id | customer_id | Identifier for a customer. | int64 | 0 | 3 |
| order_dt | order_date | Date of the order. | object | 0 | 4 |
| status | order_status | Status of the order. | object | 0 | 3 |

## Development (optional local run)
If you prefer not to use Docker:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

---

## Tests

```bash
python -m unittest -v
```

GitHub Actions runs syntax checks, unit tests, a Docker build and a container health smoke test. These tests validate response parsing without API credentials; they do not establish live provider compatibility.

## License
[MIT License](LICENSE)

---

## Architecture

```mermaid
flowchart LR
    A[CSV upload] --> B[Local pandas profiling]
    B --> P[Local profile preview and CSV export]
    B --> C[Column names and aggregate counts]
    C --> D{User approval}
    D -->|Approved| E[OpenRouter LLM]
    E --> V[Validate response against input schema]
    V --> F[Draft dictionary]
    F --> G[Human review]
```

## Design considerations

Python computes inferred types, row counts, null counts and distinct non-null counts locally. Only these profiles and column names are sent to OpenRouter after explicit approval; raw cell values are not sent. Column names and aggregate counts can still be sensitive. Generated descriptions are suggestions, not verified facts. Null and distinct counts are computed locally. Review them against source definitions and deterministic data checks before publishing. Use non-sensitive sample data unless external model processing has been explicitly approved.

## Future Ideas
- Add Excel and Markdown export
- Support multiple file uploads
- Add embeddings-based column matching
- Deploy to Streamlit Cloud / Hugging Face Spaces

---

**Melissa Nicholas**  
Senior Analytics Engineer | Applied Statistician | Data Nerd & Systems Thinker  
[Connect on LinkedIn](https://www.linkedin.com/in/melissa-c-nicholas/)
