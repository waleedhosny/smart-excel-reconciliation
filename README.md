# Smart Excel Reconciliation V1.0

Early-stage open-source prototype for financial reconciliation. No public adoption metrics are claimed.

## Features
- CSV and XLSX input, manual column mapping, Arabic/English interface controls.
- Exact matching by reference, currency and decimal amount.
- Ambiguous duplicates, invalid rows and unmatched transactions flagged separately.
- Excel output and synthetic sample data.

## Run
```sh
pip install -r requirements.txt
streamlit run app.py
python -m unittest discover -s tests
```

## Limitations
Only exact one-to-one matching; no fuzzy matching, date matching, split payments or automatic journal entries. First Excel sheet only. Preserve leading zeros as text in source files. Status labels are currently English. Review all results before accounting use. Run locally for sensitive data; never upload confidential data to a public repository.

## Roadmap
Arabic status labels, date filters, configurable matching rules, and additional tests.
