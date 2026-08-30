"""Field Notebook - a naturalist's observation log. Python 3.11+"""
from abc import ABC, abstractmethod
from datetime import date


class Describable(ABC):
    """Anything that can describe itself in one line."""

    @abstractmethod
    def describe(self) -> str:
        ...


class Sighting(Describable):
    """One observation of one organism."""

    def __init__(self, species: str, count: int, when: date, notes: str = ""):
        self.species = species
        self.count = count
        self.when = when
        self.notes = notes

    def describe(self) -> str:
        return f"{self.count}x {self.species} on {self.when}"


class BirdSighting(Sighting):
    def __init__(self, species, count, when, heard_only=False, notes=""):
        super().__init__(species, count, when, notes)
        self.heard_only = heard_only

    def describe(self) -> str:
        how = "heard" if self.heard_only else "seen"
        return f"{self.count}x {self.species} ({how}) on {self.when}"


class TreeSighting(Sighting):
    def __init__(self, species, count, when, height_m=0.0, notes=""):
        super().__init__(species, count, when, notes)
        self.height_m = height_m

    def describe(self) -> str:
        return f"{self.species}, {self.height_m}m tall, on {self.when}"


class FieldNotebook:
    """HAS-A list of sightings. Note: it does NOT extend list."""

    def __init__(self, owner: str):
        self.owner = owner
        self._sightings: list[Sighting] = []

    def add(self, s: Sighting) -> None:
        self._sightings.append(s)

    def total_organisms(self) -> int:
        return sum(s.count for s in self._sightings)

    def species_seen(self) -> list[str]:
        return sorted({s.species for s in self._sightings})

    def busiest_species(self) -> str:
        totals = {}
        for s in self._sightings:
            totals[s.species] = totals.get(s.species, 0) + s.count
        return max(totals, key=totals.get)

    def sightings_over(self, n: int) -> list[Sighting]:
        return [s for s in self._sightings if s.count > n]

    def report(self) -> None:
        print(f"--- {self.owner}'s notebook ---")
        for s in self._sightings:
            print("  " + s.describe())


def main():
    nb = FieldNotebook("A. Naturalist")
    nb.add(BirdSighting("Marbled Murrelet", 2, date(2026, 3, 14), heard_only=True))
    nb.add(TreeSighting("Coast Redwood", 1, date(2026, 3, 14), height_m=87.4))
    nb.add(BirdSighting("Steller's Jay", 6, date(2026, 3, 15)))
    nb.add(Sighting("Banana Slug", 3, date(2026, 3, 15)))
    nb.add(TreeSighting("Douglas Fir", 4, date(2026, 3, 16), height_m=52.0))

    nb.report()
    print("Total organisms:", nb.total_organisms())
    print("Species seen:", nb.species_seen())
    print("Busiest species:", nb.busiest_species())
    print("Sightings over 2:", [s.describe() for s in nb.sightings_over(2)])


if __name__ == "__main__":
    main()
