# CSV First Look

## What this does

This program opens a CSV file and prints how many rows it has. For each column, it tries to show a simple range and average if the values look numeric.

## Why I made it

I want to learn how data tools begin with plain files before using bigger libraries.

## Run it

```bash
python csv_summary.py sample.csv
```

It only uses Python 3. There is a tiny sample file in this repo.

## What I am learning

- Reading rows with the CSV module
- Handling numbers and text
- Calculating min, max and mean

## Limits

This is only a quick summary. It does not handle every CSV format or explain what the data means.

## Next idea

Add a way to choose one column and sort its values.