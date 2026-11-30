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
	ship = SpaceStation(
		station_id="ISS01",
        name="International Space Station",
        crew_size=7,
        power_level=95.5,
        oxygen_level=98.0
        last_maintenance=datetime.now()
	)
	print(ship)
	print("\nAttempting to create invalid station:")

if __name__ == '__main__':
	print("Space Station Data Validation")
	print("========================================")
	print("Valid station created:")
	print(ship)