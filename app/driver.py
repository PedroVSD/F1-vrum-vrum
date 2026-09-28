from dataclasses import dataclass


@dataclass
class Driver:
    def __init__(self, name: str, number: int, team: str) -> None:
        self.name: str = name
        self.number: int = number
        self.team: str = team
