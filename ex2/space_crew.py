from enum import Enum
from pydantic import BaseModel, ValidationError, Field, model_validator
from datetime import datetime
from typing import Self


class Rank(Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def mission_validator(self) -> Self:
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")

        if not self.crew:
            raise ValueError("Must have at least one Commander or Captain")
        else:
            has_commander = False
            has_captain = False
            for crew_member in self.crew:
                if crew_member.rank is Rank.CAPTAIN:
                    has_captain = True
                elif crew_member.rank is Rank.COMMANDER:
                    has_commander = True
            if not has_commander and not has_captain:
                raise ValueError(
                    "Mission must have at least one Commander or Captain"
                )

        if self.duration_days > 365:
            count_experienced = 0
            for crew_member in self.crew:
                if crew_member.years_experience >= 5:
                    count_experienced += 1
            if len(self.crew) / 2 > count_experienced:
                raise ValueError(
                    "Long missions (> 365 days) need 50% "
                    "experienced crew (5+ years)"
                )

        for crew_member in self.crew:
            if not crew_member.is_active:
                raise ValueError("All crew members must be active")
        return self


def main() -> None:
    print("Space Mission Crew Validation")
    print("=========================================")

    try:

        commander_member = CrewMember(
            member_id="CM001",
            name="Sarah Connor",
            rank=Rank.COMMANDER,
            age=42,
            specialization="Mission Command",
            years_experience=14,
            is_active=True,
        )

        lieutenant_member = CrewMember(
            member_id="CM002",
            name="John Smith",
            rank=Rank.LIEUTENANT,
            age=34,
            specialization="Navigation",
            years_experience=8,
            is_active=True,
        )

        officer_member = CrewMember(
            member_id="CM003",
            name="Alice Johnson",
            rank=Rank.OFFICER,
            age=29,
            specialization="Engineering",
            years_experience=4,
            is_active=True,
        )

        space_mission = SpaceMission(
            mission_name="Mars Colony Establishment",
            launch_date=datetime(2026, 12, 1, 10, 0, 0),
            mission_id="M2024_MARS",
            destination="Mars",
            duration_days=900,
            budget_millions=2500.0,
            crew=[commander_member, officer_member, lieutenant_member],
        )
    except ValidationError as e:
        errors = e.errors()
        for error in errors:
            error_message = str(error["msg"])
            if error_message.startswith("Value error, "):
                error_message = error_message.removeprefix("Value error, ")
            print(error_message)
        return

    print("Valid mission created:")
    print(f"Mission: {space_mission.mission_name}")
    print(f"ID: {space_mission.mission_id}")
    print(f"Destination: {space_mission.destination}")
    print(f"Duration: {space_mission.duration_days} days")
    print(f"Budget: ${space_mission.budget_millions}M")
    print(f"Crew size: {len(space_mission.crew)}")
    print("Crew members:")
    for crew_member in space_mission.crew:
        print(
            f"- {crew_member.name} ({crew_member.rank.value}) - "
            f"{crew_member.specialization}"
        )

    print("\n=========================================")
    print("Expected validation error:")

    try:
        SpaceMission(
            mission_name="Orbital Relay",
            launch_date=datetime(2026, 12, 10, 8, 0, 0),
            mission_id="M2025_RELAY",
            destination="Low Earth Orbit",
            duration_days=120,
            budget_millions=300.0,
            crew=[lieutenant_member, officer_member],
        )
    except ValidationError as e:
        errors = e.errors()
        for error in errors:
            error_message = str(error["msg"])
            if error_message.startswith("Value error, "):
                error_message = error_message.removeprefix("Value error, ")
            print(error_message)


if __name__ == "__main__":
    main()
