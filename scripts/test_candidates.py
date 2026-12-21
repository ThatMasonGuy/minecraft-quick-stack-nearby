import unittest

from candidates import matrix


class CandidateTests(unittest.TestCase):
    def test_mixed_subset(self):
        jobs = matrix("1.20.5-1.21.8,neoforge-1.20.5-1.21.8", "1.21.1,1.21.8", "")
        self.assertEqual([job["games"] for job in jobs], ["1.21.1 1.21.8"] * 2)

    def test_default_is_fabric(self):
        self.assertTrue(all(not job["profile"].startswith("neoforge-") for job in matrix("", "", "")))

    def test_selection_errors(self):
        for args in [("bogus", "", ""), ("1.21.11,1.21.11", "", ""), ("1.21.11", "26.4", ""),
                     ("neoforge-1.21.11", "", "ClientOnly")]:
            with self.assertRaises(ValueError):
                matrix(*args)
