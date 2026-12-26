import unittest
from astrbot_plugin_maimai.libraries.rating_gain import rating_gain, sssp_rating


class RatingGainTest(unittest.TestCase):
    def test_existing_score_replaces_itself(self):
        for full in (True, False):
            self.assertEqual(rating_gain(310, 300, 280, full)[0], 10)

    def test_new_chart_replaces_lowest_only_when_full(self):
        self.assertEqual(rating_gain(310, None, 280, True)[0], 30)
        self.assertEqual(rating_gain(265, None, 280, False)[0], 265)

    def test_no_gain(self):
        self.assertEqual(rating_gain(280, None, 280, True)[0], 0)
        self.assertEqual(rating_gain(279, 280, 265, True)[0], 0)

    def test_sssp(self):
        self.assertEqual(sssp_rating(13.8), 310)
        self.assertEqual(sssp_rating(15), 337)
