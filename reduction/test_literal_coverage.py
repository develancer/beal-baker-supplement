"""Exercise the full-height literal job with its originally missed pivot."""

import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import powers


class LiteralCoverage(unittest.TestCase):
    def test_skipped_pivot_in_fresh_and_cached_reports(self):
        args = [13,178,13218,13238]
        with tempfile.TemporaryDirectory() as work_dir:
            work = Path(work_dir)
            original = work / "original"
            original.mkdir()
            source = powers.SEGMENTED.read_text()
            needle = "            visit(b, sign, ranges[sign], chart_mask & (1u << sign));"
            self.assertEqual(source.count(needle),1)
            replacement = "            if (b != 13237)\n" + needle
            altered = work / "segmented.cpp"
            altered.write_text(source.replace(needle,replacement))

            native,binary = powers.build(original,{"literal"})["literal"]
            with patch.object(powers,"SEGMENTED",altered):
                mutant,_ = powers.build(work,{"literal"})["literal"]
            genuine,shortened = [json.loads(subprocess.check_output([exe,*map(str,args)]))
                                 for exe in (native,mutant)]
            self.assertEqual(genuine["signed_counts"],shortened["signed_counts"])
            self.assertEqual(genuine["witnesses"],shortened["witnesses"])
            self.assertEqual(genuine["root_brackets"],[144341,802,373012])
            self.assertEqual(shortened["root_brackets"],[142731,801,364238])
            self.assertEqual(powers.literal_hits(args,genuine),[])
            with self.assertRaisesRegex(ArithmeticError,"literal exact root bracket counts"):
                powers.literal_hits(args,shortened)

            # The digest binds the deliberately altered transcript, so the
            # exact count comparison must also run when loading a checkpoint.
            checkpoint = work / "checkpoint.json"
            powers.save_result(checkpoint,"literal",args,binary,shortened)
            restored,_ = powers.completed_result(checkpoint,"literal",args,binary)
            with self.assertRaisesRegex(ArithmeticError,"literal exact root bracket counts"):
                powers.literal_hits(args,restored)

            dropped = {**genuine, "segments": genuine["segments"][:-1]}
            with self.assertRaisesRegex(ArithmeticError,"missing or extra literal segments"):
                powers.literal_hits(args,dropped)


if __name__ == "__main__":
    unittest.main()
