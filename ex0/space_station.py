from pydantic import BaseModel, Field, ValidationError
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime = Field(default=datetime)
    is_operational: bool = Field(default=True)
    notes: str | None = Field(default=None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")

    try:
        space_station = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime(2026, 12, 1, 10, 0, 0),
            notes="Operational"
        )
    except ValidationError as e:
        errors = e.errors()
        for error in errors:
            print(error["msg"])
        return

    print("Valid station created:")
    print(f"ID: {space_station.station_id}")
    print(f"Name: {space_station.name}")
    print(f"Crew: {space_station.crew_size} people")
    print(f"Power: {space_station.power_level}%")
    print(f"Oxygen: {space_station.oxygen_level}%")
    print(f"Status: {space_station.notes}")

    print("\n========================================")

    print("Expected validation error:")

    try:
        space_station_error = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=21,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime(2026, 12, 1, 10, 0, 0),
            notes="Operational"
        )
    except ValidationError as e:
        errors = e.errors()
        for error in errors:
            print(error["msg"])
        return

    print("Valid station created:")
    print(f"ID: {space_station_error.station_id}")
    print(f"Name: {space_station_error.name}")
    print(f"Crew: {space_station_error.crew_size} people")
    print(f"Power: {space_station_error.power_level}%")
    print(f"Oxygen: {space_station_error.oxygen_level}%")
    print(f"Status: {space_station_error.notes}")


if __name__ == "__main__":
    main()
