# Near-Earth Objects Analysis

A Python command-line application for exploring NASA/JPL near-Earth object
data. The tool loads asteroid and comet data from CSV/JSON files, connects each
object to its close approaches to Earth, and lets users inspect or query the
dataset with composable filters.

This project was completed on March 24, 2026 for Udacity's Advanced Python
Techniques course in the Intermediate Python Nanodegree and later polished as a
portfolio project.

## Project Highlights

- Parses large NASA/JPL CSV and JSON datasets with the Python standard library.
- Models near-Earth objects and close approaches as linked Python objects.
- Supports command-line inspection by designation or name.
- Filters approaches by date range, distance, velocity, diameter, and hazardous
  status.
- Streams query results with generators so result limiting does not require
  loading every match into memory.
- Exports query results to CSV or JSON.
- Includes a 73-test `unittest` suite covering extraction, database linking,
  filtering, limiting, querying, and serialization.

## Tech Stack

- Python 3.6+
- Standard library only: `argparse`, `cmd`, `csv`, `datetime`, `json`,
  `itertools`, `operator`, `pathlib`, and `unittest`
- NASA/JPL near-Earth object and close-approach data snapshots

## Dataset

The repository includes the data snapshot used by the project:

- `data/neos.csv`: near-Earth object metadata from NASA/JPL's small-body
  database
- `data/cad.json`: close-approach records from NASA/JPL CNEOS covering known
  approaches between 1900 and 2100 within 1 astronomical unit

NASA updates its live datasets frequently, so the files in this repository are
best understood as a reproducible course/project snapshot.

![NASA/JPL small-body query screenshot](res/neos-sbdb-query.png)

## Repository Structure

```text
.
├── data/                 # Included NASA/JPL data snapshot
├── res/                  # Reference image for the source query
├── tests/                # Unit tests and smaller fixture datasets
├── database.py           # Links NEOs to approaches and serves queries
├── extract.py            # Loads CSV/JSON data into models
├── filters.py            # Query filter objects and result limiting
├── helpers.py            # Datetime parsing/formatting helpers
├── main.py               # CLI entry point and interactive shell
├── models.py             # NearEarthObject and CloseApproach models
└── write.py              # CSV/JSON export helpers
```

## Getting Started

Clone the repository and run the tests:

```bash
git clone https://github.com/devin-thomas/near-earth-objects-analysis.git
cd near-earth-objects-analysis
python -m unittest -v
```

No third-party packages are required.

## Usage

Show the CLI help:

```bash
python main.py --help
```

Inspect a specific near-Earth object:

```bash
python main.py inspect --pdes 433
```

Example output:

```text
NEO 433 (Eros) has a diameter of 16.840 km and is not potentially hazardous.
```

Query close approaches for a specific date:

```bash
python main.py query --date 2020-01-01 --limit 3
```

Example output:

```text
At 2020-01-01 00:54, '2020 AY1' approaches Earth at a distance of 0.02 au and a velocity of 5.62 km/s.
At 2020-01-01 02:06, '2019 YK' approaches Earth at a distance of 0.04 au and a velocity of 7.36 km/s.
At 2020-01-01 03:31, '2013 EC20' approaches Earth at a distance of 0.16 au and a velocity of 2.79 km/s.
```

Find high-risk close approaches with multiple filters:

```bash
python main.py query --max-distance 0.1 --min-velocity 35 --min-diameter 2.5 --hazardous
```

Export results:

```bash
python main.py query --start-date 2020-01-01 --end-date 2020-12-31 --hazardous --max-distance 0.1 --limit 5 --outfile results.json
python main.py query --date 2020-01-01 --limit 5 --outfile results.csv
```

Use the interactive shell to load the dataset once and run repeated commands:

```bash
python main.py interactive
```

## Validation

Run the full test suite:

```bash
python -m unittest -v
```

Current result:

```text
Ran 73 tests in 1.626s

OK
```

## Skills Demonstrated

- Object-oriented Python modeling
- Data extraction and transformation from structured files
- CLI application design with `argparse`
- Iterator/generator-based data pipelines
- Predicate composition for flexible filtering
- CSV and JSON serialization
- Unit testing with realistic fixtures

## Acknowledgments

Project data comes from NASA/JPL's Center for Near Earth Object Studies and
Small-Body Database tools. The original project prompt and starter structure
were provided by Udacity.
