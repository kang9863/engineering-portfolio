import unittest
from datetime import datetime, timezone

from usage import Event, summarize


class UsageTests(unittest.TestCase):
    def test_one_instant_two_reporting_calendars(self):
        instant = datetime.fromisoformat("2026-12-31T15:30:00+00:00")
        events = [Event(instant, 150)]
        utc = summarize(events, as_of=instant, zone="UTC")
        kst = summarize(events, as_of=instant, zone="Asia/Seoul")
        self.assertEqual((utc.month, utc.today, utc.estimated_month_end), ("2026-12", 150, 150))
        self.assertEqual((kst.month, kst.today, kst.estimated_month_end), ("2027-01", 150, 4650))

    def test_all_month_lengths(self):
        for year, month, days in [(2026, 2, 28), (2028, 2, 29), (2026, 4, 30), (2026, 7, 31)]:
            with self.subTest(year=year, month=month):
                now = datetime(year, month, 2, tzinfo=timezone.utc)
                report = summarize([Event(now, 200)], as_of=now, zone="UTC")
                self.assertEqual(report.estimated_month_end, 100 * days)
                self.assertEqual(report.total, 200)

    def test_missing_and_recorded_zero_are_distinct(self):
        now = datetime(2026, 5, 1, tzinfo=timezone.utc)
        empty = summarize([], as_of=now, zone="UTC")
        zero = summarize([Event(now, 0)], as_of=now, zone="UTC")
        self.assertEqual((empty.today, empty.estimated_month_end), (None, None))
        self.assertEqual((zero.today, zero.estimated_month_end), (0, 0))

    def test_cutoff_and_local_month_boundaries(self):
        events = [
            Event(datetime.fromisoformat("2026-12-31T14:59:59+00:00"), 800),
            Event(datetime.fromisoformat("2026-12-31T15:00:00+00:00"), 30),
            Event(datetime.fromisoformat("2027-01-01T01:00:00+09:00"), 20),
            Event(datetime.fromisoformat("2027-01-02T12:00:01+09:00"), 900),
        ]
        now = datetime.fromisoformat("2027-01-02T12:00:00+09:00")
        result = summarize(events, as_of=now, zone="Asia/Seoul")
        self.assertEqual(result.total, 50)
        self.assertIsNone(result.today)

    def test_rejects_ambiguous_time_and_invalid_counts(self):
        with self.assertRaises(ValueError):
            Event(datetime(2026, 1, 1), 1)
        with self.assertRaises(ValueError):
            summarize([], as_of=datetime(2026, 1, 1), zone="UTC")
        for count in (-1, 0.5, True):
            with self.assertRaises(ValueError):
                Event(datetime(2026, 1, 1, tzinfo=timezone.utc), count)


if __name__ == "__main__":
    unittest.main()
