"""Offline regressions for feedback, identity and subscription handling."""
import unittest
from unittest.mock import patch

import seen
import refresh
from jwlib import subscription_links


class FeedbackTests(unittest.TestCase):
    def test_ignore_test_ids_and_flags(self):
        rows = [{'id': 'a', 'action': 'decline'}, {'id': 'b', 'test': True}]
        self.assertEqual(seen.history(rows, {'a'}), ([], []))

    def test_replay_and_undo(self):
        a = {'id': 'a', 'action': 'rate', 'rating': 8}
        b = dict(a, id='b', rating=9)
        c = {'id': 'c', 'action': 'undo', 'undoes': 'b'}
        self.assertEqual(seen.history([a, b, a, c], set()), ([a, b, c], [a]))

    def test_conflicting_ids(self):
        with self.assertRaises(ValueError):
            seen.history([{'id': 'x', 'action': op} for op in ['rate', 'watched']], set())

    def test_medium_and_numeric_id(self):
        film = {'title': 'Example', 'type': 'movie', 'action': 'watched', 'tmdb': 7}
        with patch.object(seen, 'FB', [film]), patch.object(seen, 'ROWS', []):
            self.assertIsNone(seen.seen('Example', 7, 'show'))
            self.assertIsNone(seen.seen('Example', 8, 'movie'))
            self.assertEqual(seen.seen('Alternate title', '7', 'movie'), film)

    def test_manual_and_shield_history(self):
        row = {'medium': 'movie', 'title': 'Title (2010)', 'year': 2010, 'hi': 7}
        event = {'title': 'Title', 'type': 'movie', 'tmdb': 55, 'action': 'rate', 'rating': 8}
        with patch.object(seen, 'FB', [event]), patch.object(seen, 'ROWS', [row]):
            self.assertEqual(seen.seen('Title', 55, 'movie', 2010), event)
            self.assertIsNone(seen.seen('Title', 56, 'show', 2010))
            self.assertIsNone(seen.seen('Title', 57, 'movie', 2021))
            self.assertEqual(seen.seen('Title', None, 'movie', 2010), event)


class AvailabilityTests(unittest.TestCase):
    def test_base_subscriptions(self):
        offers = [{'package': {'clearName': name}, 'monetizationType': kind,
                   'standardWebURL': 'https://www.hulu.com/watch/example'}
                  for name, kind in [('Hulu', 'FLATRATE'), ('HBO Max Amazon Channel', 'FLATRATE'),
                                     ('Netflix', 'ADS'), ('Amazon Prime Video', 'RENT'),
                                     ('Disney Plus', 'BUY'), ('HiDive', 'FREE')]]
        self.assertEqual(subscription_links({'offers': offers}),
                         {'Hulu': 'https://www.hulu.com/watch/example'})

    def test_remote_identity(self):
        item = dict(type='show', imdb='tt1234567', tmdb=10, year=2021)
        node = {'objectType': 'SHOW', 'content': {'externalIds': {'imdbId': item['imdb'], 'tmdbId': '10'},
                'fullPath': '/us/tv-show/test', 'originalReleaseYear': 2021}}
        self.assertTrue(refresh.match(item, node))
        for change in [dict(type='movie'), dict(year=2022), dict(imdb='tt1234568'), dict(tmdb=12)]:
            self.assertFalse(refresh.match(dict(item, **change), node))

    def test_wrong_region_or_service(self):
        for url in ['https://www.hbomax.com/au/en/show/example', 'https://www.hulu.com/watch/test',
                    'https://www.hbomax.com.example.org/show/example', 'https://www.hbomax.com/']:
            with self.assertRaises(ValueError):
                refresh.check_link('HBO Max', url)


if __name__ == '__main__':
    unittest.main()
