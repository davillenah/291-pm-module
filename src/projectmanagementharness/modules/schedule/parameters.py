"""Inputs of the schedule: the activities with their links, cost and man-hours, the period of the curve."""
from dataclasses import dataclass

from projectmanagementharness.core.errors import ParameterError
from projectmanagementharness.core.parameters import ParameterReader


@dataclass(frozen=True)
class Link:
    id: str
    lag: float


@dataclass(frozen=True)
class Activity:
    id: str
    name: str
    discipline: str
    duration: float
    predecessors: tuple
    cost: float
    hours: float


@dataclass(frozen=True)
class Parameters:
    activities: tuple
    period_days: float
    currency: str
    source: str


def _links(x):
    found = []
    for i, item in enumerate(x.raw("predecessors", [])):
        if isinstance(item, str):
            found.append(Link(item, 0.0))
        elif isinstance(item, dict) and isinstance(item.get("id"), str) and isinstance(item.get("lag_days", 0), (int, float)):
            found.append(Link(item["id"], float(item.get("lag_days", 0))))
        else:
            raise ParameterError(f"{x._where('predecessors')}[{i}]: an activity id, or {{id, lag_days}}")
    return tuple(found)


def parse(raw):
    root = ParameterReader(raw, "schedule")
    activities = tuple(Activity(x.text("id"), x.text("name"), x.text("discipline"), x.number("duration_days", 0, 100000), _links(x),
                                x.number("cost", 0, default=0.0), x.number("man_hours", 0, default=0.0)) for x in root.items("activities"))
    ids = [a.id for a in activities]
    if not activities or len(set(ids)) != len(ids):
        raise ParameterError("schedule.activities: at least one activity, each with its own id")
    for a in activities:
        unknown = [l.id for l in a.predecessors if l.id not in ids]
        if unknown:
            raise ParameterError(f"schedule.activities: {a.id} follows {unknown[0]}, which is not declared")
    return Parameters(activities, root.number("period_days", 1, 365), root.text("currency"), root.text("source"))
