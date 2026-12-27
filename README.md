# Resume Matcher AI

A simple AI-based Resume Matcher project using Python.

## Project Features

- Generates 300 synthetic candidates.
- Generates 60 job postings.
- Generates 1,200 application outcomes.
- Uses a fixed random seed (42) for reproducible data.
- Runs on a normal laptop CPU.
- Includes automated testing with pytest.

## Project Structure

```text
resume-matcher-ai/
├── src/
│   └── matcher/
│       ├── __init__.py
│       ├── data_gen.py
│       ├── api/
│       ├── ranking/
│       ├── safety/
│       └── taxonomy/
├── data/
│   └── synthetic/
│       ├── candidates.jsonl
│       ├── jobs.jsonl
│       └── applications.jsonl
├── tests/
│   └── test_data_gen.py
├── requirements.txt
├── .env.example
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd resume-matcher-ai
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Generate the dataset

```bash
python src/matcher/data_gen.py
```

## Run Tests

```bash
python -m pytest tests/test_data_gen.py -v
```

## Dataset Information

| Dataset | Records |
|---|---:|
| Candidates | 300 |
| Job Postings | 60 |
| Applications | 1,200 |

All generated data is synthetic and uses random seed 42.

## Requirements

- Python 3.10 or newer
- pytest 8.3.5

## License

For educational and internship purposes.