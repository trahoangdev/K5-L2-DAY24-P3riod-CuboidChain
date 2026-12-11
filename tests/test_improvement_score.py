import unittest
from scripts.improvement_score import improvement_rate, group_score


class ImprovementScoreTest(unittest.TestCase):
    def test_reduction_partially_meets_target(self):
        self.assertAlmostEqual(improvement_rate(0.20, 0.10, 0.15), 0.5)

    def test_increasing_metric_uses_same_formula(self):
        self.assertEqual(improvement_rate(10, 20, 15), 0.5)

    def test_unchanged_worse_and_equal_target_are_zero(self):
        for before, target, after in [(3, 0, 3), (3, 0, 4), (0, 0, 0)]:
            with self.subTest(before=before, target=target, after=after):
                self.assertEqual(improvement_rate(before, target, after), 0)

    def test_exceeding_target_is_capped_at_one(self):
        self.assertEqual(improvement_rate(3, 1, 0), 1)

    def test_missing_or_nonfinite_measurement_is_zero(self):
        for before, target, after in [(None, 0, 0), (3, None, 0), (3, 0, None), (float('nan'), 0, 0), (3, 0, float('inf'))]:
            with self.subTest(before=before, target=target, after=after):
                self.assertEqual(improvement_rate(before, target, after), 0)

    def test_missing_member_stays_in_group_denominator(self):
        members = [{"before": None, "target": 0, "after": 0}] + [
            {"before": 3, "target": 0, "after": 0} for _ in range(3)]
        result = group_score(members)
        self.assertEqual(result['rates'], [0, 1, 1, 1])
        self.assertEqual(result['score_out_of_7'], 5.25)

    def test_empty_team_is_not_silently_scored(self):
        with self.assertRaises(ValueError):
            group_score([])


if __name__ == '__main__':
    unittest.main()
