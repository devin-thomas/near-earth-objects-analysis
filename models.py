"""Represent models for near-Earth objects and their close approaches.

The `NearEarthObject` class represents a near-Earth object. Each has a unique
primary designation, an optional unique name, an optional diameter, and a flag
for whether the object is potentially hazardous.

The `CloseApproach` class represents a close approach to Earth by an NEO. Each
has an approach datetime, a nominal approach distance, and a relative approach
velocity.

A `NearEarthObject` maintains a collection of its close approaches, and a
`CloseApproach` maintains a reference to its NEO.

The functions that construct these objects use information extracted from the
data files from NASA, so these objects should be able to handle all of the
quirks of the data set, such as missing names and unknown diameters.
"""
import math

from helpers import cd_to_datetime, datetime_to_str


class NearEarthObject:
    """A near-Earth object (NEO).

    An NEO encapsulates semantic and physical parameters about the object, such
    as its primary designation (required, unique), IAU name (optional), diameter
    in kilometers (optional - sometimes unknown), and whether it's marked as
    potentially hazardous to Earth.

    A `NearEarthObject` also maintains a collection of its close approaches -
    initialized to an empty collection, but eventually populated in the
    `NEODatabase` constructor.
    """

    def __init__(self, **info):
        """Create a new `NearEarthObject`.

        :param info: A dictionary of excess keyword arguments supplied to the constructor.
        """
        self.designation = info.get("designation")

        # In neos.csv, missing values are empty strings.
        # or None neatly converts empty string to None
        self.name = info.get("name") or None

        diameter = info.get("diameter")
        self.diameter = float(diameter) if diameter else float("nan")

        # Check for 'hazardous' (boolean for tests), fallback to 'pha' (from CSV)
        hazardous = info.get("hazardous", info.get("pha", ""))
        if isinstance(hazardous, str):
            # .strip().upper() handles sneaky whitespaces or lowercase letters!
            self.hazardous = hazardous.strip().upper() == "Y"
        else:
            self.hazardous = bool(hazardous)

        # Create an empty initial collection of linked approaches.
        self.approaches = []

    @property
    def fullname(self):
        """Return a representation of the full name of this NEO."""
        if self.name:
            return f"{self.designation} ({self.name})"
        return f"{self.designation}"

    def __str__(self):
        """Return `str(self)`."""
        diam_str = (
            "an unknown diameter"
            if math.isnan(self.diameter)
            else f"a diameter of {self.diameter:.3f} km"
        )
        is_hazardous = "is" if self.hazardous else "is not"
        return f"NEO {self.fullname} has {diam_str} and {is_hazardous} potentially hazardous."

    def serialize(self):
        """Return a JSON/CSV-friendly representation of this NEO."""
        return {
            "designation": self.designation,
            "name": self.name or "",
            "diameter_km": self.diameter,
            "potentially_hazardous": self.hazardous,
        }

    def __repr__(self):
        """Return `repr(self)`, a computer-readable string representation of this object."""
        return (
            f"NearEarthObject(designation={self.designation!r}, name={self.name!r}, "
            f"diameter={self.diameter:.3f}, hazardous={self.hazardous!r})"
        )


class CloseApproach:
    """A close approach to Earth by an NEO.

    A `CloseApproach` encapsulates information about the NEO's close approach to
    Earth, such as the date and time (in UTC) of closest approach, the nominal
    approach distance in astronomical units, and the relative approach velocity
    in kilometers per second.

    A `CloseApproach` also maintains a reference to its `NearEarthObject` -
    initially, this information (the NEO's primary designation) is saved in a
    private attribute, but the referenced NEO is eventually replaced in the
    `NEODatabase` constructor.
    """

    def __init__(self, **info):
        """Create a new `CloseApproach`.

        :param info: A dictionary of excess keyword arguments supplied to the constructor.
        """
        self._designation = str(info.get("designation", ""))

        # cad.json provides the time under 'cd', which needs parsing
        time = info.get("time")
        self.time = cd_to_datetime(time) if time else None

        self.distance = float(info.get("distance", 0.0))
        self.velocity = float(info.get("velocity", 0.0))

        # Create an attribute for the referenced NEO, originally None.
        self.neo = None

    @property
    def time_str(self):
        """Return a formatted representation of this `CloseApproach`'s approach time."""
        if self.time:
            return datetime_to_str(self.time)
        return "an unknown time"

    def __str__(self):
        """Return `str(self)`."""
        neo_name = self.neo.fullname if self.neo else self._designation
        var_1 = f"At {self.time_str}, '{neo_name}' "
        var_2 = f"approaches Earth at a distance of {self.distance:.2f} au"
        var_3 = f" and a velocity of {self.velocity:.2f} km/s."
        return var_1 + var_2 + var_3

    def serialize(self):
        """Return a JSON/CSV-friendly representation of this close approach."""
        return {
            "datetime_utc": datetime_to_str(self.time),
            "distance_au": self.distance,
            "velocity_km_s": self.velocity,
            "neo": self.neo.serialize() if self.neo else None,
        }

    def __repr__(self):
        """Return `repr(self)`, a computer-readable string representation of this object."""
        return (
            f"CloseApproach(time={self.time_str!r}, distance={self.distance:.2f}, "
            f"velocity={self.velocity:.2f}, neo={self.neo!r})"
        )
