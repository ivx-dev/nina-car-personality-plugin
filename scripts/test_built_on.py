"""built_on.verdict on invented rule sets: the car's director, and each way of not being it."""
import unittest

from built_on import verdict

MUST = {"vouched", "put_shown"}
NEVER = {"answered", "by_request"}


class BuiltOn(unittest.TestCase):
    def test_the_cars_director(self):
        self.assertEqual(verdict(MUST, NEVER, {"vouched", "put_shown", "declined"}), [])

    def test_another_director_has_the_hidden_rules_and_lacks_the_cars(self):
        wrong = verdict(MUST, NEVER, {"answered", "by_request", "declined"})
        self.assertEqual(len(wrong), 2)
        self.assertIn("put_shown vouched", wrong[0])
        self.assertIn("answered by_request", wrong[1])

    def test_the_cars_units_with_one_rule_not_hidden(self):
        wrong = verdict(MUST, NEVER, {"vouched", "put_shown", "answered"})
        self.assertEqual(wrong, ["its director has rules the car's hides: answered"])

    def test_one_of_the_cars_rules_missing(self):
        self.assertEqual(verdict(MUST, NEVER, {"vouched"}), ["its director lacks the car's rules: put_shown"])


if __name__ == "__main__":
    unittest.main()
