import unittest

from pathlib import Path\nfrom tempfile import TemporaryDirectory\n\nfrom tools.hourly_energy_model import read_hourly_csv, simulate


class HourlyEnergyModelTests(unittest.TestCase):
    def rows(self, values):
        return [
            {
                "timestamp": f"2026-01-01T{hour:02d}:00:00+00:00",
                "facility_load_mw": load,
                "onsite_renewable_mw": solar,
                "contracted_renewable_mw": 0,
                "firm_clean_mw": 0,
            }
            for hour, (load, solar) in enumerate(values)
        ]

    def test_surplus_charges_battery_and_later_serves_load(self):
        result = simulate(
            self.rows([(1, 2), (2, 0)]),
            {
                "battery_capacity_mwh": 1,
                "battery_power_mw": 1,
                "battery_reserve_fraction": 0,
                "initial_soc_fraction": 0,
                "round_trip_efficiency": 1,
            },
        )["summary"]
        self.assertEqual(result["battery_charge_input_mwh"], 1)
        self.assertEqual(result["battery_discharge_output_mwh"], 1)
        self.assertEqual(result["grid_import_mwh"], 0)
        self.assertEqual(result["clean_energy_share_of_load_percent"], 100)

    def test_battery_losses_reduce_deliverable_energy(self):
        result = simulate(
            self.rows([(1, 2), (2, 0)]),
            {
                "battery_capacity_mwh": 1,
                "battery_power_mw": 1,
                "battery_reserve_fraction": 0,
                "initial_soc_fraction": 0,
                "round_trip_efficiency": 0.81,
            },
        )["summary"]
        self.assertAlmostEqual(result["battery_discharge_output_mwh"], 0.81)
        self.assertAlmostEqual(result["grid_import_mwh"], 1.19)

    def test_grid_limit_reports_unserved_load(self):
        result = simulate(
            self.rows([(2, 0)]),
            {"grid_import_limit_mw": 1},
        )["summary"]
        self.assertEqual(result["grid_import_mwh"], 1)
        self.assertEqual(result["unserved_load_mwh"], 1)

    def test_clean_supply_is_used_before_grid(self):
        result = simulate(
            self.rows([(3, 1)]),
            {},
        )["summary"]
        self.assertEqual(result["direct_clean_energy_to_load_mwh"], 1)
        self.assertEqual(result["grid_import_mwh"], 2)

    def test_battery_reserve_is_preserved(self):
        result = simulate(
            self.rows([(2, 0)]),
            {
                "battery_capacity_mwh": 2,
                "battery_power_mw": 2,
                "battery_reserve_fraction": 0.5,
                "initial_soc_fraction": 0.5,
                "round_trip_efficiency": 1,
            },
        )["summary"]
        self.assertEqual(result["battery_discharge_output_mwh"], 0)
        self.assertEqual(result["battery_soc_end_mwh"], 1)

    def test_invalid_initial_state_rejected(self):
        with self.assertRaises(ValueError):
            simulate(
                self.rows([(1, 0)]),
                {"battery_capacity_mwh": 2, "battery_reserve_fraction": 0.5,
                 "initial_soc_fraction": 0.2},
            )

    def test_zero_capacity_cannot_have_power_rating(self):
        with self.assertRaises(ValueError):
            simulate(self.rows([(1, 0)]), {"battery_power_mw": 1})

    def test_csv_reader_rejects_hourly_gaps(self):
        content = (
            "timestamp,facility_load_mw,onsite_renewable_mw,contracted_renewable_mw,firm_clean_mw\\n"
            "2026-01-01T00:00:00Z,1,0,0,0\\n"
            "2026-01-01T02:00:00Z,1,0,0,0\\n"
        )
        with TemporaryDirectory() as directory:
            path = Path(directory) / "profile.csv"
            path.write_text(content, encoding="utf-8")
            with self.assertRaises(ValueError):
                read_hourly_csv(path)

    def test_empty_profile_rejected(self):
        with self.assertRaises(ValueError):
            simulate([], {})


if __name__ == "__main__":
    unittest.main()
