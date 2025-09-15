import json
import os
import tempfile
import unittest

from icls_to_vscode import icls_to_vscode_theme


class TestIclsToVSCode(unittest.TestCase):
    def test_convert_example(self):
        here = os.path.dirname(__file__)
        sample = os.path.join(here, 'examples', 'Colorful_Darcula_Theme.icls')
        self.assertTrue(os.path.exists(sample), 'Example .icls not found')

        theme = icls_to_vscode_theme(sample)
        # Basic schema shape
        self.assertIn('colors', theme)
        self.assertIn('tokenColors', theme)
        self.assertIsInstance(theme['tokenColors'], list)

        # Ensure at least some token scopes mapped
        scopes = [tc['scope'] for tc in theme['tokenColors'] if 'scope' in tc]
        self.assertTrue(any(s in scopes for s in ['keyword', 'string', 'comment.line']))

        # Write and validate JSON
        with tempfile.TemporaryDirectory() as td:
            outp = os.path.join(td, 'out.json')
            with open(outp, 'w', encoding='utf-8') as f:
                json.dump(theme, f)
            with open(outp, 'r', encoding='utf-8') as f:
                loaded = json.load(f)
            self.assertEqual(loaded['name'], os.path.splitext(os.path.basename(sample))[0])


if __name__ == '__main__':
    unittest.main()
