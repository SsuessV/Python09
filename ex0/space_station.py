from pydantic import BaseModel, Field, ValidationError
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: str | None = Field(default=None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")

    valid_ship = SpaceStation(
        station_id="ISS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance=datetime.now()
    )
    print("Valid station created:")
    print(f"ID: {valid_ship.station_id}")
    print(f"Name: {valid_ship.name}")
    print(f"Crew: {valid_ship.crew_size} people")
    print(f"Power: {valid_ship.power_level}%")
    print(f"Oxygen: {valid_ship.oxygen_level}%")
    status = (
        'Operational' if valid_ship.is_operational == True
        else 'Non-operational'
    )
    print(f"Status: {status}")
    print("\n========================================")
    print("Unexpected validation error:")

    try:
        invalid_ship = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=27,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime.now()
        )
        print(invalid_ship.crew_size)

    except ValidationError as e:
        print(e.errors()[0]["msg"])

if __name__ == '__main__':
    main()
