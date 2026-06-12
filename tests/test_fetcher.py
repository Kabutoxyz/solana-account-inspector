import unittest
from inspector.fetcher import AccountFetcher
class TestFetcher(unittest.TestCase):
    def test_init(self): self.assertIsNotNone(AccountFetcher())
if __name__ == '__main__': unittest.main()
