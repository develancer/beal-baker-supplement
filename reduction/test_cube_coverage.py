"""Check the reported single-cube omission with actual compiled jobs."""

import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import powers


class CubeCoverage(unittest.TestCase):
    def test_skipped_interval_in_fresh_and_cached_reports(self):
        args = ["pair",120,4,11,1282,1538]
        with tempfile.TemporaryDirectory() as work_dir:
            work = Path(work_dir)
            original = work / "original"
            original.mkdir()
            omitted = work / "omitted.cpp"
            source = powers.INPUT["cube"].read_text()
            needle = '        search.pivot(b, mode == "pair" ? q : 1);'
            self.assertEqual(source.count(needle),1)
            omitted.write_text(source.replace(needle,"        ++search.pivots;\n        continue;\n" + needle))

            native,binary = powers.build(original,{"cube"})["cube"]
            with patch.dict(powers.INPUT, {"cube": omitted}):
                mutant,_ = powers.build(work,{"cube"})["cube"]
            genuine,shortened = [json.loads(subprocess.check_output([exe,*map(str,args)]))
                                 for exe in (native,mutant)]
            for key in ("pivots","raw_pairs","witnesses","complete"):
                self.assertEqual(genuine[key],shortened[key])
            self.assertEqual((genuine["pivots"],genuine["raw_pairs"]),(256,274877906688))
            self.assertEqual(genuine["roots"],[34137,35573])
            self.assertEqual(shortened["roots"],[0,0])
            self.assertEqual(powers.cube_hits(args,genuine),[])
            with self.assertRaisesRegex(ArithmeticError,"single-cube exact root counts"):
                powers.cube_hits(args,shortened)

            name = "cube"
            checkpoint = work / "checkpoint.json"
            powers.save_result(checkpoint,name,args,binary,shortened)
            restored,_ = powers.completed_result(checkpoint,name,args,binary)
            with self.assertRaisesRegex(ArithmeticError,"single-cube exact root counts"):
                powers.cube_hits(args,restored)

    def test_missing_comparison_interval(self):
        data = json.loads(powers.CUBE_COMPARISON.read_bytes())
        indexes = [i for i,row in enumerate(data["jobs"]) if row[:4] == [4,11,1282,1538]]
        self.assertEqual(len(indexes),1)
        del data["jobs"][indexes[0]]
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "shortened.json"
            path.write_text(json.dumps(data))
            with patch.object(powers,"CUBE_COMPARISON",path):
                powers.cube_comparison.cache_clear()
                try:
                    with self.assertRaisesRegex(ArithmeticError,"cube comparison coverage"):
                        powers.cube_comparison()
                finally:
                    powers.cube_comparison.cache_clear()


if __name__ == "__main__":
    unittest.main()
