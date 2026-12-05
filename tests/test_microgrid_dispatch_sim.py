import unittest
import numpy as np

from tools.microgrid_dispatch_sim import dispatch, summarize


class MicrogridDispatchTests(unittest.TestCase):
    def test_zero_initial_soc_does_not_create_free_energy(self):
        pv = np.zeros(8760)
        load = np.full(8760, 100.0)
        result = dispatch(pv, 0, load, 1000)
        summary = summarize(result)
        self.assertEqual(summary["renewable_pct"], 0)
        self.assertAlmostEqual(summary["generator_gwh"], 0.876)

    def test_pv_surplus_charges_battery_for_later_deficit(self):
        pv = np.zeros(8760)
        load = np.ones(8760)
        pv[0] = 2
        result = dispatch(pv, 1, load, 2, dod=1, eol=1, rte=1, crate_h=1)
        self.assertEqual(result["dis"][1], 1)
        self.assertEqual(result["gen"][1], 0)

    def test_round_trip_losses_are_applied(self):
        pv = np.zeros(8760)
        load = np.ones(8760)
        pv[0] = 2
        result = dispatch(pv, 1, load, 2, dod=1, eol=1, rte=0.81, crate_h=1)
        self.assertAlmostEqual(result["dis"][1], 0.81)

    def test_invalid_profile_rejected(self):
        with self.assertRaises(ValueError):
            dispatch([-1] * 8760, 1, 1, 0)

    def test_generator_capacity_limit_reports_unserved_energy(self):
        pv = np.zeros(8760)
        load = np.full(8760, 100.0)
        result = dispatch(pv, 0, load, 0, generator_kw=60)
        summary = summarize(result)
        self.assertEqual(result["gen"][0], 60)
        self.assertEqual(result["unserved"][0], 40)
        self.assertAlmostEqual(summary["unserved_load_gwh"], 0.3504)
        self.assertEqual(summary["generator_peak_kw"], 60)

    def test_unlimited_generator_remains_default(self):
        pv = np.zeros(8760)
        load = np.full(8760, 100.0)
        result = dispatch(pv, 0, load, 0)
        self.assertEqual(result["gen"][0], 100)
        self.assertEqual(result["unserved"][0], 0)

    def test_14_day_window_reported(self):
        result = dispatch(np.zeros(8760), 0, 1, 0)
        summary = summarize(result)
        self.assertEqual(summary["worst_14d_mwh"], 336 / 1000)


if __name__ == "__main__":
    unittest.main()
