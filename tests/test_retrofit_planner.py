import unittest
from tools.retrofit_planner import calculate


class PlannerTests(unittest.TestCase):
    def test_energy_balance(self):
        r = calculate({
            "average_facility_load_mw": 10,
            "onsite_solar_dc_mw": 2,
            "solar_specific_yield_kwh_per_kw_year": 1500,
            "contracted_renewable_mwh_per_year": 50000
        })
        self.assertEqual(r["annual_facility_energy_mwh"], 87600)
        self.assertEqual(r["onsite_solar_energy_mwh_per_year"], 3000)
        self.assertEqual(r["renewable_annual_coverage_percent"], 60.5)
        self.assertEqual(r["annual_clean_energy_shortfall_mwh"], 34600)

    def test_battery_autonomy(self):
        r = calculate({
            "average_facility_load_mw": 10,
            "critical_load_fraction": 0.5,
            "battery_nameplate_mwh": 10,
            "battery_power_mw": 6
        })
        self.assertEqual(r["battery_deliverable_energy_after_reserve_mwh"], 7.69)
        self.assertEqual(r["estimated_battery_autonomy_hours"], 1.54)
        self.assertTrue(r["battery_power_covers_assumed_critical_load"])

    def test_zero_load_rejected(self):
        with self.assertRaises(ValueError):
            calculate({"average_facility_load_mw": 0})

    def test_fraction_above_one_rejected(self):
        with self.assertRaises(ValueError):
            calculate({"average_facility_load_mw": 1, "critical_load_fraction": 1.2})

    def test_missing_battery_means_zero_autonomy(self):
        r = calculate({"average_facility_load_mw": 2})
        self.assertEqual(r["estimated_battery_autonomy_hours"], 0)
        self.assertFalse(r["battery_power_covers_assumed_critical_load"])


if __name__ == "__main__":
    unittest.main()
