# Financial-Management-System

A Python project that shows how one idea (managing financial transactions) grows from a simple text-file program into a full desktop GUI. The repo has four versions, each building on the last.

## Versions

| File | Interface | Storage | Highlights |
|------|-----------|---------|------------|
| `v1_text_file_cli.py` | Command line | `transactions.txt` | Basic add / view / search / update / delete |
| `v2_json_cli.py` | Command line | `transactions.json` | JSON storage, date and description fields, required-field check |
| `v3_json_cli_advanced.py` | Command line | `transactions.json` | Auto-generated IDs, numeric amounts, search by amount / description / date, delete confirmation |
| `v4_gui_app.py` | Tkinter GUI | `transactions.json` | Dark theme, rounded buttons, live search, summary cards, sortable-looking table |

## Features

- Add, view, update and delete transactions
- Search transactions (by ID in v1/v2; by amount, description or date in v3; live keyword search in v4)
- Persistent storage between runs
- GUI summary cards: total amount, transaction count, highest transaction
- Click a table row to load it into the form

## Requirements

- Python 3.8+
- No external libraries (Tkinter ships with standard Python installs)

## How to run

```bash
git clone https://github.com/<your-username>/financial-record-management.git
cd financial-record-management

python v1_text_file_cli.py
python v2_json_cli.py
python v3_json_cli_advanced.py
python v4_gui_app.py
```

## ⚠️ Important: data compatibility

v2, v3 and v4 all use the same `transactions.json` file, but they store data differently:

| Version | ID | Amount |
|---------|----|--------|
| v2 | text typed by user | text |
| v3 | auto-generated integer | number |
| v4 | text typed by user | number |

Do not point different versions at the same file. Delete `transactions.json` (or run each version in its own folder) when switching versions.

## Data format (v3 / v4)

```json
[
    {
        "id": "1",
        "date": "2026-12-11",
        "amount": 2500.0,
        "description": "Groceries"
    }
]
```

## Known limitations

- Versions use different data formats (see above)
- Limited date validation
- Amounts must be positive; there is no income/expense type yet
- Data files are created in the folder you run the program from

## Roadmap

- [ ] Shared `core.py` used by both CLI and GUI
- [ ] One common data format
- [ ] Income / expense categories
- [ ] Date validation
- [ ] Export to CSV
- [ ] Unit tests


## Author

Your Name: https://github.com/Adnang005
