"""No-data checks of the confirmation boundary and immutable protocol."""
from pathlib import Path
import json
import tempfile
import unittest
import pandas as pd
import advanced_utils as au
import confirmation_utils as cu

class ConfirmationTests(unittest.TestCase):
    def test_frozen_protocol_matches_implementation(self):
        cu.verify_protocol(Path(__file__).with_name('CONFIRMATION_PROTOCOL.json'))

    def test_year_boundaries(self):
        rows = pd.DataFrame({'date': pd.to_datetime([
            '2011-12-31', '2012-01-01', '2012-12-31', '2013-01-01'])})
        history, period = cu.split_confirmation(rows)
        self.assertEqual(list(history.index), [0])
        self.assertEqual(list(period.index), [1, 2])

    def test_tampered_or_reselected_protocol_fails(self):
        original = json.loads(Path(__file__).with_name('CONFIRMATION_PROTOCOL.json').read_text())
        original['payload']['selected']['alpha'] = 100
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'tampered.json'
            path.write_text(json.dumps(original))
            with self.assertRaises(ValueError):
                cu.verify_protocol(path)
            original['sha256'] = au.canonical_hash(original['payload'])
            path.write_text(json.dumps(original))
            with self.assertRaises(ValueError):
                cu.verify_protocol(path)

if __name__ == '__main__':
    unittest.main()
