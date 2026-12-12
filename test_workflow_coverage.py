"""Check that aggregate success requires the specified component coverage."""

from contextlib import redirect_stdout
from io import StringIO
import json
import sys
import unittest
from unittest.mock import patch

from verify import check_fns_levels, check_lower_bands, check_quintic_345, check_rational_345, main


class WorkflowCoverage(unittest.TestCase):
    def test_septic_commands_run_once(self):
        independence = 'septic/independence.py'
        fano = 'septic/full/fano_branches.py'
        fixed_field = 'septic/check.py'
        hunter = 'septic/full/hunter/verify.py'
        quick = [independence, 'septic/check_linear.py', 'septic/verify.py', fano]
        arithmetic = [independence, fixed_field, fano]
        full = [*arithmetic, 'septic/full/irreducibility/check.py', hunter]
        sage_and_gp = ('--gp', 'septic-gp', '--sage-python', 'sage-python')

        for flags, expected in (
            ([], quick),
            (['--quick'], quick),
            (['--arithmetic'], arithmetic),
            (['--septic'], full),
            (['--section', 'septic'], full),
            (['--replay'], full),
            (['--replay', '--fresh-searches'], full),
        ):
            with self.subTest(flags=flags):
                with (
                    patch.object(sys, 'argv', ['verify.py', *flags]),
                    patch.dict('os.environ', {'SEPTIC_GP': 'septic-gp', 'SAGE_PYTHON': 'sage-python'},
                               clear=True),
                    patch('verify.run') as run,
                    patch('verify.replay_pure') as pure,
                    redirect_stdout(StringIO()),
                ):
                    main()

                commands = [tuple(map(str, call.args[2:])) for call in run.call_args_list
                            if call.args[:2] == (sys.executable, '-B')
                            and str(call.args[2]).startswith('septic/')]
                self.assertEqual([command[0] for command in commands], expected)
                for command in commands:
                    if command[0] == fixed_field:
                        self.assertEqual(command[1:], sage_and_gp)
                    if command[0] == hunter:
                        self.assertIn('--full', command)
                        self.assertEqual('--independent' in command, '--fresh-searches' in flags)
                if hunter in expected:
                    pure.assert_called_once()
                    self.assertEqual(pure.call_args.args[1:], ('--complete', *sage_and_gp))
                else:
                    pure.assert_not_called()

    def test_full_replay_checks_each_saved_input_once(self):
        bounds = "eleventh/bounds.py"
        older = "eleventh/older.py"
        reference = "eleventh/reference.py"
        carriers = "eleventh/verify.py"
        even_scope = "reduction/inputs/modular/even/lean_scope.py"
        census = "reduction/census.py"
        levels = ("test-gp", "-q", "-f", "reduction/inputs/modular/cartan/levels.gp")
        for mode, carrier_flags in (
            ("--quick", ()),
            ("--arithmetic", ("--pilot",)),
            ("--replay", ("--domains", "--native")),
        ):
            with (
                self.subTest(mode=mode),
                patch.object(sys, "argv", ["verify.py", mode]),
                patch.dict("os.environ", {"GP": "test-gp"}, clear=True),
                patch("verify.run") as run,
                patch("verify.replay_pure"),
                redirect_stdout(StringIO()),
            ):
                main()
                commands = [tuple(map(str, call.args[2:])) for call in run.call_args_list
                            if call.args[:2] == (sys.executable, "-B")]
                for script in ("reduction/envelope.py", census, bounds, older, reference, carriers):
                    self.assertEqual(sum(call[0] == script for call in commands), 1, script)
                streams = ("reduction/streams.py",)
                self.assertEqual(commands.count(streams), int(mode != "--replay"))
                self.assertIn((older,), commands)
                self.assertEqual((even_scope,) in commands, mode == "--quick")
                gp_checks = [call for call in run.call_args_list if tuple(map(str, call.args)) == levels]
                self.assertEqual(len(gp_checks), int(mode != "--quick"))
                if mode != "--quick":
                    self.assertIs(gp_checks[0].kwargs["validate"], check_fns_levels)
                    self.assertIn(("reduction/modular.py", "all"), commands)
                carrier_call = next(call[1:] for call in commands if call[0] == carriers)
                if mode == "--replay":
                    self.assertEqual(carrier_call[:2], carrier_flags)
                    census_call = next(call for call in commands if call[0] == census)
                    self.assertEqual(census_call[1], "--work")
                else:
                    self.assertEqual(carrier_call, carrier_flags)

    def test_newform_output_requires_all_levels_and_the_summary(self):
        levels = (3, 6, 9, 18, 27, 54, 96, 288, 864)
        rows = [f'[{level}, 0, 0, []]' for level in levels]
        summary = '22 rational forms, 2 quadratic orbits, and 1 surplus 288d1 form.'
        check_fns_levels('\n'.join([*rows, summary]))
        for shortened in ([], rows, [*rows[:-1], summary]):
            with self.subTest(lines=len(shortened)), self.assertRaisesRegex(ValueError, 'incomplete'):
                check_fns_levels('\n'.join(shortened))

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
