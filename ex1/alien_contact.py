from pydantic import BaseModel, ValidationError, model_validator, Field
from datetime import datetime
from enum import Enum
from typing import Self


class ContactType(Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(default=None, max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode='after')
    def validator(self) -> Self:
        if not self.contact_id.startswith("AC"):
            raise ValueError(
                "Contact ID must start with \"AC\" (Alien Contact)"
            )

        if self.contact_type is ContactType.PHYSICAL:
            if not self.is_verified:
                raise ValueError("Physical contact reports must be verified")

        if self.contact_type is ContactType.TELEPATHIC:
            if self.witness_count < 3:
                raise ValueError(
                    "Telepathic contact requires at least 3 witnesses"
                )

        if self.signal_strength > 7.0:
            if self.message_received is None:
                raise ValueError(
                    "Strong signals (> 7.0) should include received messages"
                )
        return self


def main() -> None:
    print("Alien Contact Log Validation")
    print("======================================")

    try:
        alien_contact = AlienContact(
            contact_id="AC_2024_001",
            timestamp=datetime(2026, 12, 1, 10, 0, 0),
            contact_type=ContactType.RADIO,
            location="Area 51, Nevada",
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=5,
            message_received="'Greetings from Zeta Reticuli'"
        )
    except ValidationError as e:
        errors = e.errors()
        for error in errors:
            error_message = str(error["msg"])
            if error_message.startswith("Value error, "):
                error_message = error_message.removeprefix("Value error, ")
            print(error_message)
        return

    print("Valid contact report:")
    print(f"ID: {alien_contact.contact_id}")
    print(f"Type: {alien_contact.contact_type.value}")
    print(f"Location: {alien_contact.location}")
    print(f"Signal: {alien_contact.signal_strength}/10")
    print(f"Duration: {alien_contact.duration_minutes} minutes")
    print(f"Witnesses: {alien_contact.witness_count}")
    print(f"Message: {alien_contact.message_received}")

    print("\n======================================")
    print("Expected validation error:")

    try:
        alien_contact_error = AlienContact(
            contact_id="AC_2024_001",
            timestamp=datetime(2026, 12, 1, 10, 0, 0),
            contact_type=ContactType.TELEPATHIC,
            location="Area 51, Nevada",
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=2,
            message_received="'Greetings from Zeta Reticuli'",
        )
    except ValidationError as e:
        errors = e.errors()
        for error in errors:
            error_message = str(error["msg"])
            if error_message.startswith("Value error, "):
                error_message = error_message.removeprefix("Value error, ")
            print(error_message)
        return

    print("Valid contact report:")
    print(f"ID: {alien_contact_error.contact_id}")
    print(f"Type: {alien_contact_error.contact_type.value}")
    print(f"Location: {alien_contact_error.location}")
    print(f"Signal: {alien_contact_error.signal_strength}/10")
    print(f"Duration: {alien_contact_error.duration_minutes} minutes")
    print(f"Witnesses: {alien_contact_error.witness_count}")
    print(f"Message: {alien_contact_error.message_received}")


if __name__ == "__main__":
    main()
