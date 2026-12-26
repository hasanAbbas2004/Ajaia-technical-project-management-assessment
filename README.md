# Dispatch Exception Triage: Technical Project Management Assessment

A small Python script that cleans a FreightWorks exception export, counts exceptions by event type and flags any record it can't confidently clean.

## Setup

You need Python 3.8 or later. There is nothing else to install.

```
git clone https://github.com/hasanAbbas2004/Ajaia-technical-project-management-assessment.git
cd Ajaia-technical-project-management-assessment
python --version
```

On Mac or Linux, use `python3` instead of `python`.

## Run it

```
python clean_exceptions.py
```

This reads `exceptions.csv`, prints the summary and writes `cleaned_exceptions.csv`.

To use your own files:

```
python clean_exceptions.py input.csv output.csv
```

The input needs these columns: `exception_id`, `terminal`, `event_type`, `carrier_code`, `event_ts`. The output file is overwritten if it already exists.

## Test it

```
python -m unittest -v
```

You should see 15 tests and `OK` at the end.

## Files

| File | What it is |
|---|---|
| [submission.md](submission.md) | Full answers to the tasks |
| [tasks.md](tasks.md) | Short version of the answers |
| [decision logs.md](<decision logs.md>) | Who decided what, and why |
| [clean_exceptions.py](clean_exceptions.py) | The script |
| [test_clean_exceptions.py](test_clean_exceptions.py) | The tests |
| [exceptions.csv](exceptions.csv) | Sample data (Material 3) |
| [cleaned_exceptions.csv](cleaned_exceptions.csv) | The script's output |
