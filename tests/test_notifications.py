import datetime
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'scripts'))
from notify import candidates


class NotificationTest(unittest.TestCase):
    def test_silent_cards_are_excluded_from_immediate_and_weekly_push(self):
        date = datetime.datetime.now(datetime.timezone.utc).isoformat()
        normal = {'id': 'new', 'publishedAt': date}
        silent = {'id': 'silent', 'publishedAt': date, 'sendNotification': False}
        current = {'cards': [normal, silent]}
        self.assertEqual([normal], candidates(current, {}, 'often'))
        self.assertEqual([normal], candidates(current, {}, 'weekly'))
        self.assertEqual([], candidates(current, current, 'often'))
