"""Critical path method and an even spread of cost and hours. Pure: days, no dates, no formatting."""
from dataclasses import dataclass

from projectmanagementharness.core.errors import ParameterError


@dataclass(frozen=True)
class Timing:
    early_start: float
    early_finish: float
    late_start: float
    late_finish: float

    @property
    def total_float(self):
        return self.late_start - self.early_start


def order(activities):
    """Activities in an order where every predecessor comes first; a loop is an error."""
    by_id, done, result, visiting = {a.id: a for a in activities}, set(), [], set()

    def visit(a):
        if a.id in done:
            return
        if a.id in visiting:
            raise ParameterError(f"schedule.activities: the links make a loop through {a.id}")
        visiting.add(a.id)
        for link in a.predecessors:
            visit(by_id[link.id])
        visiting.discard(a.id)
        done.add(a.id)
        result.append(a)
    for a in activities:
        visit(a)
    return result


def cpm(activities):
    """Forward and backward pass with finish-to-start links and lags: id -> Timing, and the project duration."""
    sequence = order(activities)
    early = {}
    for a in sequence:
        start = max((early[l.id][1] + l.lag for l in a.predecessors), default=0.0)
        early[a.id] = (start, start + a.duration)
    finish = max(f for _, f in early.values())
    successors = {a.id: [] for a in activities}
    for a in activities:
        for l in a.predecessors:
            successors[l.id].append((a.id, l.lag))
    late = {}
    for a in reversed(sequence):
        end = min((late[s][0] - lag for s, lag in successors[a.id]), default=finish)
        late[a.id] = (end - a.duration, end)
    return {i: Timing(*early[i], *late[i]) for i in early}, finish


def s_curve(activities, timings, period, finish):
    """Cumulative (period end, cost, hours) with each activity spread evenly between its early dates."""
    ends, t = [], 0.0
    while t < finish:
        t = min(t + period, finish)
        ends.append(t)
    rows = []
    for end in ends:
        cost = hours = 0.0
        for a in activities:
            s, f = timings[a.id].early_start, timings[a.id].early_finish
            share = 1.0 if f <= end else (0.0 if s >= end or f == s else (end - s) / (f - s))
            cost += share * a.cost
            hours += share * a.hours
        rows.append((end, cost, hours))
    return rows


def hours_by_discipline(activities):
    found = {}
    for a in activities:
        found[a.discipline] = found.get(a.discipline, 0.0) + a.hours
    return found
