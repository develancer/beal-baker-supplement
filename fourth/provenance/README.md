# Historical five-field diagnostics

The four diagnostics here preserve earlier computations and their sources. The proof replay uses the arithmetic programs at `fourth/` and certifies its own central class-group input. [Section 4 proof replay](../README.md)

Run these optional commands from `fourth/provenance/`. The first pair uses PARI/GP and Python with python-flint. Choose fresh paths for the source work copy and the log directory.

```sh
python3 -B all_five.py /tmp/jaswal-work /tmp/jaswal-logs /path/to/gp /path/to/python-with-flint
python3 -I -B compare_five.py /tmp/jaswal-logs
```

The line-field diagnostic uses SageMath. The ideal-witness diagnostic uses Python with python-flint and reads both local ZIP archives from `classgroups/`.

```sh
../../sage-python.sh -I -B field_models.py
(cd classgroups && /path/to/python-with-flint -I -B verify_witnesses.py)
```

The path list records where the supplement’s source calculations were developed. [Historical paths](paths.txt) · [Recorded diagnostic results](../verified.json#L31)

## Jaswal’s source package

The directory `jaswal/` contains 45 unmodified files from Manvir Jaswal's *Programs and data for “New exponents for the generalized Fermat equation \(x^2+y^3=z^n\)”*, version 1.0, dated 1 October 2026. They are redistributed under Creative Commons Attribution 4.0 International. [Versioned Zenodo deposit](https://doi.org/10.5281/zenodo.23088537) · [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/legalcode)

`field_models.py` reads `jaswal/output/fields11_data.gp` and `all_five.py` runs selected upstream programs on a work copy for the historical diagnostics. The archive copy also preserves `jaswal/scripts/cl11_grh.gp` for provenance. The proof replay computes the class group and uses the accompanying coefficient data. [Class group](../b_class.gp) · [Coefficient data](../b_input.json)

For a byte comparison, obtain `generalized-fermat-2-3-n-data.zip` from the versioned deposit. Its SHA-256 is `7c7c18e4cc8e05d0bff32d420defa9deda1f17548ef671ebd68c4530495c12c6`. From this directory compare the retained files directly with the corresponding ZIP members.

~~~sh
python3 -I -B - /path/to/generalized-fermat-2-3-n-data.zip <<'PY'
from pathlib import Path
from sys import argv
from zipfile import ZipFile

root = Path("jaswal")
prefix = "generalized-fermat-2-3-n-data/exponents-11-17-19/p11/"
files = sorted(path for path in root.rglob("*") if path.is_file())
assert len(files) == 45
with ZipFile(argv[1]) as archive:
    for path in files:
        member = prefix + path.relative_to(root).as_posix()
        assert path.read_bytes() == archive.read(member), member
print("45 archive members match byte for byte.")
PY
~~~
