"""Check real skipped root tests and omissions in the power-search roster."""

import json
from hashlib import sha256
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import powers


class RootCoverage(unittest.TestCase):
    def actual_omission(self, family, args, marker, replacement, expected_roots):
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            plain, shortened = work / "plain", work / "shortened"
            plain.mkdir()
            shortened.mkdir()
            binaries = powers.build(plain,{family,"low-reference"})
            native,binary = binaries[family]
            reference = binaries["low-reference"][0]
            source = powers.INPUT[family].read_text()
            self.assertEqual(source.count(marker),1)
            modified = shortened / "omitted.cpp"
            modified.write_text(source.replace(marker,replacement))
            with patch.dict(powers.INPUT,{family:modified}):
                mutant,_ = powers.build(shortened,{family})[family]
            genuine, omitted = [json.loads(subprocess.check_output([exe,*map(str,args)]))
                                for exe in (native,mutant)]
            oracle = powers.LOW_CHECK["compute"](reference,120,family,4)[tuple(args)]
            if family == "odd":
                geometry = ("middle","middle_count","begin","end","raw_pairs")
                self.assertEqual([tuple(row[key] for key in geometry) for row in genuine["rows"]],
                                 [tuple(row[key] for key in geometry) for row in omitted["rows"]])
                self.assertEqual(sum(row["roots"] for row in genuine["rows"]),expected_roots)
                self.assertEqual(sum(row["roots"] for row in omitted["rows"]),0)
            else:
                self.assertEqual(genuine["roots"],expected_roots)
                self.assertEqual(omitted["roots"],[0,0,0])
                self.assertEqual(genuine["raw_pairs"],omitted["raw_pairs"])
            self.assertEqual(genuine["hits"],omitted["hits"])
            self.assertEqual(powers.classify(family,args,genuine,oracle),set())
            with self.assertRaisesRegex(ArithmeticError,"independent exact root counts"):
                powers.classify(family,args,omitted,oracle)
            self.assertEqual(sha256(native.read_bytes()).hexdigest(),binary)
            checkpoint = work / "checkpoint.json"
            powers.save_result(checkpoint,family,args,binary,omitted)
            data,_ = powers.completed_result(checkpoint,family,args,binary)
            with self.assertRaisesRegex(ArithmeticError,"independent exact root counts"):
                powers.classify(family,args,data,oracle)

    def test_skipped_odd_tests(self):
        marker = "        ++counts.exact;"
        self.actual_omission("odd",["least",5,0,120,11,13],marker,
                             "        return;\n" + marker,10468)

    def test_skipped_fourth_tests(self):
        marker = "        ++root_tests[static_cast<unsigned>(sign)];"
        self.actual_omission("fourth",["pairs",5,0,120,5,8192,10240],marker,
                             "        return;\n" + marker,[2010,2010,41])

    def test_all_families_require_every_job(self):
        for pilot in (False,True):
            plan = list(powers.jobs(pilot,"all"))
            powers.check_job_coverage(plan,pilot,"all")
            for family in (*powers.LOW_FAMILIES,"literal"):
                with self.subTest(pilot=pilot,family=family):
                    index = [i for i,(name,_) in enumerate(plan) if family == name][-1]
                    with self.assertRaises(ArithmeticError):
                        powers.check_job_coverage(plan[:index] + plan[index+1:],pilot,"all")
                    with self.assertRaises(ArithmeticError):
                        powers.check_job_coverage(plan + [plan[index]],pilot,"all")

    def test_shared_scheduler_cannot_remove_a_family_or_prime(self):
        choose = powers.selected
        with patch.object(powers,"selected",side_effect=lambda part,family: family != "cube" and choose(part,family)):
            with self.assertRaisesRegex(ArithmeticError,"power search families"):
                powers.check_job_coverage(list(powers.jobs(False,"all")),False,"all")

        bank = tuple(p for p in powers.prime_marks(5,120) if p != 13)
        with patch.object(powers,"prime_marks",return_value=bank):
            with self.assertRaisesRegex(ArithmeticError,"missing or unexpected labels"):
                powers.check_job_coverage(list(powers.jobs(False,"repeated")),False,"repeated")


if __name__ == "__main__":
    unittest.main()
