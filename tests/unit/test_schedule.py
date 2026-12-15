"""PM-PL-01: critical path, S-curve and man-hours by discipline."""
import json
import unittest

from projectmanagementharness.core.errors import ParameterError
from projectmanagementharness.modules.schedule import domain, parameters
from projectmanagementharness.modules.schedule.module import ScheduleModule
from tests.support import EXAMPLES

RAW = json.loads((EXAMPLES / "small-plant" / "inputs" / "schedule.json").read_text(encoding="utf-8"))


class ScheduleTest(unittest.TestCase):
    def setUp(self):
        self.module = ScheduleModule()
        self.p = self.module.parse(RAW)
        self.timings, self.finish, self.curve, self.hours = self.module.compute(self.p, {})

    def test_forward_and_backward_pass_with_a_lag(self):
        self.assertEqual(self.finish, 64)
        d = self.timings["D"]
        self.assertEqual((d.early_start, d.early_finish), (27, 47))  # B ends on day 25, plus a lag of 2
        self.assertEqual(self.timings["C"].total_float, 7)
        self.assertEqual(self.module.critical(self.p, self.timings), ["A", "B", "D", "F", "G"])

    def test_the_s_curve_spreads_each_activity_evenly(self):
        day, cost, hours = self.curve[1]
        self.assertEqual(day, 20)
        self.assertAlmostEqual(cost, 8000 + 12000 * 10 / 15 + 9000 * 10 / 12)
        self.assertAlmostEqual(self.curve[-1][1], sum(a.cost for a in self.p.activities))
        self.assertEqual(self.curve[-1][0], 64)

    def test_man_hours_by_discipline(self):
        self.assertEqual(self.hours["Civil"], 360 + 900)
        self.assertAlmostEqual(sum(self.hours.values()), 3220)

    def test_a_loop_and_an_unknown_predecessor_are_refused(self):
        raw = json.loads(json.dumps(RAW))
        raw["activities"][0]["predecessors"] = ["G"]
        with self.assertRaises(ParameterError):
            domain.cpm(parameters.parse(raw).activities)
        raw = json.loads(json.dumps(RAW))
        raw["activities"][1]["predecessors"] = ["Z"]
        with self.assertRaises(ParameterError):
            parameters.parse(raw)


if __name__ == "__main__":
    unittest.main()
