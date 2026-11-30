"""Run with: python .github/scripts/test_stats.py"""
import unittest
import xml.dom.minidom

import stats

USER = {
    "followers": {"totalCount": 3},
    "contributionsCollection": {"totalCommitContributions": 7, "contributionCalendar": {"totalContributions": 9}},
    "repositories": {"totalCount": 2, "nodes": [
        {"stargazerCount": 1, "languages": {"edges": [{"size": 75, "node": {"name": "Java"}}]}},
        {"stargazerCount": 4, "languages": {"edges": [{"size": 25, "node": {"name": "C<>"}}]}},
    ]},
}


class StatsTest(unittest.TestCase):
    def test_summary_adds_stars(self):
        self.assertIn(("Stars", 5), stats.summary(USER))

    def test_language_shares(self):
        self.assertEqual(stats.languages(USER), [("Java", 75.0), ("C<>", 25.0)])

    def test_no_languages(self):
        self.assertEqual(stats.languages({"repositories": {"nodes": []}}), [])

    def test_cards_are_valid_xml(self):
        xml.dom.minidom.parseString(stats.stats_card(stats.summary(USER), ""))
        xml.dom.minidom.parseString(stats.languages_card(stats.languages(USER), ""))


if __name__ == "__main__":
    unittest.main()
