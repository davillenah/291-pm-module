"""Plugin facade of the schedule."""
from pathlib import Path

from projectmanagementharness.contracts.envelope import Output
from projectmanagementharness.core import language
from projectmanagementharness.core.formatting import compact
from projectmanagementharness.core.module import Module
from projectmanagementharness.core.storage import read_json
from projectmanagementharness.modules.schedule import domain, parameters

HERE = Path(__file__).parent
EPSILON = 1e-9  # a float below it is zero: the activity is critical


def words():
    return read_json(HERE / f"words.{language.current()}.json")


def _n(value, digits=1):
    return compact(round(value, digits))


class ScheduleModule(Module):
    def parse(self, raw):
        return parameters.parse(raw)

    def compute(self, p, requirements):
        timings, finish = domain.cpm(p.activities)
        return timings, finish, domain.s_curve(p.activities, timings, p.period_days, finish), domain.hours_by_discipline(p.activities)

    @staticmethod
    def critical(p, timings):
        found = [a.id for a in p.activities if abs(timings[a.id].total_float) < EPSILON]
        return sorted(found, key=lambda i: (timings[i].early_start, timings[i].early_finish))

    def outputs(self, p, r):
        timings, finish, curve, hours = r
        rows = [dict(id=a.id, early_start=t.early_start, early_finish=t.early_finish, late_start=t.late_start, late_finish=t.late_finish,
                     total_float=t.total_float) for a in p.activities for t in [timings[a.id]]]
        return [Output("pm.schedule", dict(duration_days=finish, critical_path=self.critical(p, timings), activities=rows), "-"),
                Output("pm.s_curve", [dict(day=d, cost=round(c, 2), man_hours=round(h, 1)) for d, c, h in curve], "-"),
                Output("pm.man_hours", {k: round(v, 1) for k, v in hours.items()}, "h")]

    def markers(self, p, r):
        w, (timings, finish, curve, hours) = words(), r
        table = [w["header"], "|---|---|---|---|---|---|---|---|---|"]
        for a in p.activities:
            t = timings[a.id]
            before = ", ".join(l.id + (f" (+{_n(l.lag)})" if l.lag else "") for l in a.predecessors) or "–"
            table.append(f"| {a.id} | {a.name} | {a.discipline} | {_n(a.duration)} | {before} | {_n(t.early_start)} – {_n(t.early_finish)} | "
                         f"{_n(t.late_start)} – {_n(t.late_finish)} | {_n(t.total_float)} | {w['yes'] if abs(t.total_float) < EPSILON else ''} |")
        total_cost, total_hours = sum(a.cost for a in p.activities), sum(a.hours for a in p.activities)
        scurve = [w["curve_header"], "|---|---|---|---|---|"]
        scurve += [f"| {_n(d)} | {_n(c, 0)} | {_n(c / total_cost * 100) if total_cost else '–'} | {_n(h, 0)} | "
                   f"{_n(h / total_hours * 100) if total_hours else '–'} |" for d, c, h in curve]
        hh = [w["hours_header"], "|---|---|---|"] + [f"| {k} | {_n(v, 0)} | {_n(v / total_hours * 100) if total_hours else '–'} |"
                                                    for k, v in sorted(hours.items(), key=lambda kv: -kv[1])]
        return {"ACTIVITIES": str(len(p.activities)), "SOURCE": p.source, "PERIOD": _n(p.period_days), "CURRENCY": p.currency,
                "TABLE": "\n".join(table), "DURATION": _n(finish), "CRITICAL": " → ".join(self.critical(p, timings)),
                "CURVE": "\n".join(scurve), "HOURS": "\n".join(hh), "TOTAL_COST": _n(total_cost, 0), "TOTAL_HOURS": _n(total_hours, 0),
                "OPEN_MATTERS": "\n".join(f"- {m}" for m in w["matters"])}

    def serialize(self, p, r):
        timings, finish, curve, hours = r
        return dict(duration_days=finish, critical=self.critical(p, timings))
