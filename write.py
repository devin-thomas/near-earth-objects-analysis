"""Write a stream of close approaches to CSV or JSON.

This module exports a stream of close approaches to a CSV or a JSON file.
"""
import csv
import json


def write_to_csv(results, filename):
    """Write an iterable of `CloseApproach` objects to a CSV file.

    The precise output specification is in `README.md`. Roughly, each output row
    corresponds to the information in a single close approach from the `results`
    stream and its associated near-Earth object.

    :param results: An iterable of `CloseApproach` objects.
    :param filename: A Path-like object pointing to where the data should be saved.
    """
    fieldnames = (
        "datetime_utc",
        "distance_au",
        "velocity_km_s",
        "designation",
        "name",
        "diameter_km",
        "potentially_hazardous",
    )

    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for approach in results:
            serialized = approach.serialize()
            neo = serialized["neo"]
            row = {
                "datetime_utc": serialized["datetime_utc"],
                "distance_au": serialized["distance_au"],
                "velocity_km_s": serialized["velocity_km_s"],
                "designation": neo["designation"],
                "name": neo["name"],
                "diameter_km": neo["diameter_km"],
                "potentially_hazardous": str(neo["potentially_hazardous"]),
            }
            writer.writerow(row)


def write_to_json(results, filename):
    """Write an iterable of `CloseApproach` objects to a JSON file.

    The precise output specification is in `README.md`. Roughly, the output is a
    list containing dictionaries, each mapping key names to the corresponding
    information in the close approach and its associated near-Earth object.

    :param results: An iterable of `CloseApproach` objects.
    :param filename: A Path-like object pointing to where the data should be saved.
    """
    json_data = [approach.serialize() for approach in results]

    with open(filename, "w") as f:
        json.dump(json_data, f, indent=2)
