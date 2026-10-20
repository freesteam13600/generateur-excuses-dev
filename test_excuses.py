import unittest

from excuses import EXCUSES, generer


class TestExcuses(unittest.TestCase):
    def test_generer_trois(self):
        excuses = generer(3)
        self.assertEqual(len(excuses), 3)
        self.assertEqual(len(set(excuses)), 3)

    def test_excuses_tirees_de_la_base(self):
        self.assertTrue(all(e in EXCUSES for e in generer(10)))

    def test_trop_d_excuses_ne_crash_pas(self):
        self.assertEqual(len(generer(999)), len(EXCUSES))

    def test_zero_excuse_est_un_mensonge(self):
        self.assertEqual(generer(0), [])


if __name__ == "__main__":
    unittest.main()
