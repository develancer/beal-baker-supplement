"""Check that aggregate success requires the specified component coverage."""

import json
import unittest

from verify import check_lower_bands, check_quintic_345, check_rational_345


class WorkflowCoverage(unittest.TestCase):
    def test_completed_lower_bands(self):
        bands = [(0, 120, False), (120, 152, False), (152, 159, False),
                 (159, 176, False), (176, 184, True)]
        check_lower_bands(bands)
        with self.assertRaisesRegex(ValueError, 'do not tile'):
            check_lower_bands([bands[0], *bands[2:]])
        with self.assertRaisesRegex(ValueError, 'do not tile'):
            check_lower_bands([*bands[:-1], (176, 184, False)])

    def test_quintic_terminal_cases_and_local_results(self):
        labels = (15, 16, 23, 24, 27, 28, 29, 37, 38, 40, 41, 43, 44)
        reports = [f'GLOBAL {i} S [2] generators 1 after norm 1\nREAL {i} 1\n'
                   f'LOCAL {i} 2 remaining 0 visited 10 unresolved 0\nEMPTY {i}\n' for i in labels]
        complete = ''.join(reports)
        check_quintic_345(complete)
        for shortened in (reports[0], ''.join(reports[:-1]), complete + reports[-1]):
            with self.subTest(length=len(shortened)), self.assertRaisesRegex(ValueError, 'case list'):
                check_quintic_345(shortened)
        with self.assertRaisesRegex(ValueError, 'case 28'):
            check_quintic_345(complete.replace('LOCAL 28 2 remaining 0 visited 10 unresolved 0\n', ''))

    def test_rational_place_witnesses(self):
        primes = tuple('2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 '
                       '61 67 71 73 79 83 89 97'.split())
        rows = []
        for i, size in ((2, 1), (3, 1), (5, 2), (6, 2), (17, 1), (31, 2),
                        (32, 2), (36, 1), (47, 1), (49, 2)):
            places = (*primes, '181') if i == 49 else primes
            alphas = [[n] for n in range(1, size + 1)]
            rows.append({'index': i, 'local': dict.fromkeys(places, {}), 'remaining': alphas,
                         'witnesses': [{'alpha': alpha, 'real_x': '0',
                                        'finite_charts': dict.fromkeys(places, [0, 0])} for alpha in alphas]})

        def encode(data):
            return '\n'.join(map(json.dumps, data))

        check_rational_345(encode(rows))
        with self.assertRaisesRegex(ValueError, 'case list'):
            check_rational_345(encode(rows[:-1]))
        del rows[-1]['witnesses'][0]['finite_charts']['181']
        with self.assertRaisesRegex(ValueError, 'case 49'):
            check_rational_345(encode(rows))


if __name__ == '__main__':
    unittest.main()
