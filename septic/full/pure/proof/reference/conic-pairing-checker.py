#!/usr/bin/env python3
"""Independent stdlib FP275 reconstruction over Q(sqrt(-7)).

Typing, pin binding and rational-pair operations adapt this author's own T273
checker. The full deterministic congruence and local Hilbert formula are new
independent implementations. No producer, Sage, GP or old engine is imported.
"""
import argparse
import copy
from fractions import Fraction as Q
import hashlib
import itertools
import json
import math
from pathlib import Path
import platform
import sys

sys.set_int_max_str_digits(0)


class Invalid(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Invalid(message)


def integer(x, message="strict integer", low=None, high=None):
    require(type(x) is int, message)
    require(low is None or x >= low, message + " lower bound")
    require(high is None or x <= high, message + " upper bound")
    return x


def vector(xs, n, message="integer vector", low=None, high=None):
    require(type(xs) is list and len(xs) == n, message + " length")
    return [integer(x, message, low, high) for x in xs]


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True, allow_nan=False) + "\n").encode("ascii")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def same(a, b, message):
    require(canonical(a) == canonical(b), message)


def keys(obj, names, message):
    require(type(obj) is dict and set(obj) == set(names), message)


def parse_json(raw):
    def pairs(items):
        result = {}
        for k, v in items:
            require(k not in result, "duplicate JSON key")
            result[k] = v
        return result

    def nonfinite(x):
        raise Invalid("nonfinite JSON value " + x)
    return json.loads(raw, object_pairs_hook=pairs, parse_constant=nonfinite)


class Quadratic:
    def __init__(self, cap):
        self.cap = integer(cap, "coordinate bit limit", 8)
        self.zero = (Q(0), Q(0))
        self.one = (Q(1), Q(0))
        self.delta = (Q(0), Q(1))

    def q(self, x):
        x = Q(x)
        require(abs(x.numerator).bit_length() <= self.cap and x.denominator.bit_length() <= self.cap,
                "new rational coordinate/intermediate bit bound")
        return x

    def value(self, a=0, b=0):
        return self.q(a), self.q(b)

    def decode_q(self, x):
        n, d = vector(x, 2, "rational encoding")
        require(d > 0 and math.gcd(n, d) == 1, "canonical rational encoding")
        return self.q(Q(n, d))

    def decode(self, x):
        require(type(x) is list and len(x) == 2, "quadratic encoding")
        return self.decode_q(x[0]), self.decode_q(x[1])

    def encode(self, x):
        a, b = self.value(*x)
        return [[a.numerator, a.denominator], [b.numerator, b.denominator]]

    def neg(self, a):
        return self.value(-a[0], -a[1])

    def conjugate(self, a):
        return self.value(a[0], -a[1])

    def add(self, a, b):
        return self.value(self.q(a[0] + b[0]), self.q(a[1] + b[1]))

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def mul(self, a, b):
        aa = self.q(a[0] * b[0])
        bb = self.q(self.q(-7 * a[1]) * b[1])
        ab = self.q(a[0] * b[1])
        ba = self.q(a[1] * b[0])
        return self.value(self.q(aa + bb), self.q(ab + ba))

    def inverse(self, a):
        n = self.q(self.q(a[0] * a[0]) + self.q(self.q(7 * a[1]) * a[1]))
        require(n, "zero quadratic inverse")
        result = self.value(self.q(a[0] / n), self.q(-a[1] / n))
        require(self.mul(a, result) == self.one, "exact quadratic inverse")
        return result

    def div(self, a, b):
        return self.mul(a, self.inverse(b))

    def power(self, a, e):
        integer(e, "exact signed exponent")
        if e < 0:
            a, e = self.inverse(a), -e
        result = self.one
        while e:
            if e & 1:
                result = self.mul(result, a)
            e //= 2
            if e:
                a = self.mul(a, a)
        return result

    def total(self, xs):
        result = self.zero
        for x in xs:
            result = self.add(result, x)
        return result

    def determinant(self, rows):
        n = len(rows)
        require(n and all(len(r) == n for r in rows), "square determinant matrix")
        a, result = [list(r) for r in rows], self.one
        for j in range(n):
            pivot = next((i for i in range(j, n) if a[i][j] != self.zero), None)
            if pivot is None:
                return self.zero
            if pivot != j:
                a[j], a[pivot] = a[pivot], a[j]
                result = self.neg(result)
            result = self.mul(result, a[j][j])
            for i in range(j + 1, n):
                c = self.div(a[i][j], a[j][j])
                for l in range(j + 1, n):
                    a[i][l] = self.sub(a[i][l], self.mul(c, a[j][l]))
                a[i][j] = self.zero
        return result


def transpose(rows):
    require(rows and rows[0] and all(len(r) == len(rows[0]) for r in rows), "rectangular matrix")
    return [list(r) for r in zip(*rows)]


def identity(k, n):
    return [[k.one if i == j else k.zero for j in range(n)] for i in range(n)]


def matmul(k, a, b):
    require(a and b and all(len(r) == len(b) for r in a), "matrix product dimensions")
    bt = transpose(b)
    return [[k.total(k.mul(x, y) for x, y in zip(row, col)) for col in bt] for row in a]


def bilinear(k, a, u, v):
    require(len(u) == len(v) == len(a) and all(len(r) == len(v) for r in a), "bilinear dimensions")
    return k.total(k.mul(u[i], k.total(k.mul(a[i][j], v[j]) for j in range(len(v))))
                   for i in range(len(u)))


def encode_matrix(k, rows):
    return [[k.encode(x) for x in row] for row in rows]


def decode_matrix(k, rows, n):
    require(type(rows) is list and len(rows) == n and
            all(type(r) is list and len(r) == n for r in rows), "complete square matrix")
    return [[k.decode(x) for x in row] for row in rows]


def check_congruence(k, a, t, diagonal):
    require(len(a) == len(t) == len(diagonal) == 4, "full four-dimensional congruence")
    require(all(len(r) == 4 for r in a + t), "full four-by-four matrices")
    require(a == transpose(a), "symmetric evaluated form")
    require(all(x != k.zero for x in diagonal[:3]) and diagonal[3] == k.zero,
            "exact rank three diagonal")
    target = [[diagonal[i] if i == j else k.zero for j in range(4)] for i in range(4)]
    require(matmul(k, matmul(k, transpose(t), a), t) == target,
            "entire transpose(T) A T equality")
    det = k.determinant(t)
    require(det in (k.one, k.neg(k.one)), "full unimodular congruence determinant")
    radical = [r[3] for r in t]
    require(any(x != k.zero for x in radical), "nonzero radical column")
    require(all(k.total(k.mul(x, y) for x, y in zip(row, radical)) == k.zero for row in a),
            "whole radical equation")
    return det


def diagonalize(k, a):
    require(len(a) == 4 and all(len(r) == 4 for r in a) and a == transpose(a),
            "full symmetric four-by-four input")
    columns = identity(k, 4)
    diagonal = []
    for step in range(4):
        pivot = next((j for j in range(step, 4)
                      if bilinear(k, a, columns[j], columns[j]) != k.zero), None)
        if pivot is None:
            pair = next(((i, j) for i in range(step, 4) for j in range(i + 1, 4)
                         if bilinear(k, a, columns[i], columns[j]) != k.zero), None)
            if pair is None:
                break
            i, j = pair
            columns[i] = [k.add(x, y) for x, y in zip(columns[i], columns[j])]
            pivot = i
        columns[step], columns[pivot] = columns[pivot], columns[step]
        v = columns[step]
        d = bilinear(k, a, v, v)
        require(d != k.zero, "nonzero deterministic pivot")
        diagonal.append(d)
        for j in range(step + 1, 4):
            c = k.div(bilinear(k, a, v, columns[j]), d)
            columns[j] = [k.sub(x, k.mul(c, y)) for x, y in zip(columns[j], v)]
    require(len(diagonal) == 3, "evaluated form must have rank exactly three")
    diagonal.append(k.zero)
    t = transpose(columns)
    det = check_congruence(k, a, t, diagonal)
    quaternion = [k.neg(k.mul(diagonal[0], diagonal[1])), k.neg(k.mul(diagonal[0], diagonal[2]))]
    require(all(x != k.zero for x in quaternion), "nonzero even-Clifford quaternion parameters")
    return t, det, diagonal, quaternion


def valuation_rational(x, p):
    x = Q(x)
    if not x:
        return None
    a, b = abs(x.numerator), x.denominator
    result = 0
    while a % p == 0:
        a //= p
        result += 1
    while b % p == 0:
        b //= p
        result -= 1
    return result


def valuation(k, a, p):
    require(a != k.zero and p in (5, 7), "nonzero fixed odd local domain")
    va, vb = valuation_rational(a[0], p), valuation_rational(a[1], p)
    if p == 5:
        choices = [v for v in (va, vb) if v is not None]
    else:
        choices = ([] if va is None else [2 * va]) + ([] if vb is None else [2 * vb + 1])
    return min(choices)


def rational_residue(x, p):
    x = Q(x)
    require(x.denominator % p != 0, "integral rational residue coefficient")
    return x.numerator * pow(x.denominator, -1, p) % p


def residue_mul5(a, b):
    return [(a[0] * b[0] - 7 * a[1] * b[1]) % 5,
            (a[0] * b[1] + a[1] * b[0]) % 5]


def residue_power5(a, e):
    integer(e, "finite residue exponent", 0)
    result = [1, 0]
    while e:
        if e & 1:
            result = residue_mul5(result, a)
        e //= 2
        if e:
            a = residue_mul5(a, a)
    return result


def local_parameter(k, a, p):
    require(p in (5, 7), "fixed place")
    uniformizer = k.value(5) if p == 5 else k.delta
    v = valuation(k, a, p)
    unit = k.mul(a, k.power(uniformizer, -v))
    require(valuation(k, unit, p) == 0 and k.mul(unit, k.power(uniformizer, v)) == a,
            "exact uniformizer/unit normalization")
    if p == 5:
        residue = [rational_residue(x, p) for x in unit]
        require(any(residue), "nonzero full F25 residue")
        value = residue_power5(residue, 12)
        require(value in ([1, 0], [4, 0]), "full F25 Euler character")
        character = 1 if value == [1, 0] else -1
    else:
        residue = [rational_residue(unit[0], 7)]
        require(valuation_rational(unit[1], 7) is None or valuation_rational(unit[1], 7) >= 0,
                "integral delta coefficient after ramified normalization")
        require(residue[0] != 0, "nonzero F7 residue")
        value = pow(residue[0], 3, 7)
        require(value in (1, 6), "F7 Euler character")
        character = 1 if value == 1 else -1
    return {"value": k.encode(a), "valuation": v, "unit": k.encode(unit),
            "residue": residue, "character": character}


def sign_power(sign, exponent):
    integer(sign, "sign", -1, 1)
    require(sign != 0, "unit sign")
    integer(exponent, "integer sign exponent")
    return sign if exponent % 2 else 1


def hilbert(k, x, y, p):
    a, b = local_parameter(k, x, p), local_parameter(k, y, p)
    q = 25 if p == 5 else 7
    sign = (sign_power(-1, a["valuation"] * b["valuation"] * ((q - 1) // 2)) *
            sign_power(a["character"], b["valuation"]) *
            sign_power(b["character"], a["valuation"]))
    require(sign in (-1, 1), "odd Hilbert sign")
    return {"p": p, "residue_cardinality": q,
            "uniformizer": k.encode(k.value(5) if p == 5 else k.delta),
            "parameters": [a, b], "hilbert_sign": sign, "invariant_bit": (1 - sign) // 2}


LABELS = ["W", "P", "R", "U", "V"]


def source_models(source):
    rows = source["models"]
    require(type(rows) is list and len(rows) == 2, "both full source models")
    same([r["index"] for r in rows], [0, 1], "literal own source model order")
    return rows


def decoded_inputs(k, sources):
    rows = {name: source_models(cert) for name, cert in sources.items()}
    matrices, points = [], []
    for i in (0, 1):
        literal = rows["octad"][i]["matrix"]
        require(type(literal) is list and len(literal) == 4 and
                all(type(r) is list and len(r) == 4 for r in literal), "full linear symmetric matrix")
        matrix = []
        for row in literal:
            decoded = []
            for coeffs in row:
                require(type(coeffs) is list and len(coeffs) == 3, "all X,Y,Z coefficients")
                decoded.append([k.decode(x) for x in coeffs])
            matrix.append(decoded)
        require(matrix == transpose(matrix), "literal source matrix symmetry")
        w, p = rows["infinity"][i]["point"], rows["zero"][i]["point"]
        remaining = rows["remaining"][i]
        same(remaining["known_points"], [{"label": "P", "point": p}, {"label": "W", "point": w}],
             "whole physical known-point associations")
        require(len(remaining["infinity7"]) == 2, "both saved infinity7 points")
        literals = [w, p, remaining["R"]["point"]] + [r["point"] for r in remaining["infinity7"]]
        own = []
        for literal_point in literals:
            require(type(literal_point) is list and len(literal_point) == 3, "literal projective coordinates")
            point = [k.decode(x) for x in literal_point]
            require(point[0] == k.one, "original leading-one projective representative")
            own.append(point)
        matrices.append(matrix)
        points.append(own)
    for i in range(4):
        for j in range(4):
            require([k.conjugate(x) for x in matrices[0][i][j]] == matrices[1][i][j],
                    "complete source linear-matrix conjugation")
    for p, q in zip(points[0], points[1]):
        require([k.conjugate(x) for x in p] == q, "complete literal source-point conjugation")
    return matrices, points


def point_record(k, matrix, point, label):
    a = [[k.total(k.mul(c, x) for c, x in zip(coefficients, point))
          for coefficients in row] for row in matrix]
    t, det, diagonal, quaternion = diagonalize(k, a)
    return {"label": label, "coordinates": [k.encode(x) for x in point],
            "matrix_rows": encode_matrix(k, a), "congruence_rows": encode_matrix(k, t),
            "congruence_determinant": k.encode(det), "diagonal": [k.encode(x) for x in diagonal],
            "quaternion": [k.encode(x) for x in quaternion],
            "places": [hilbert(k, *quaternion, p) for p in (5, 7)]}


def differences(points):
    require(type(points) is list and len(points) == 5, "all five boundary point records")
    same([r["label"] for r in points], LABELS, "point order W,P,R,U,V")
    result = []
    for j, p in enumerate((5, 7)):
        bits = []
        for row in points:
            require(len(row["places"]) == 2, "both local places")
            same([v["p"] for v in row["places"]], [5, 7], "literal local place order")
            bits.append(integer(row["places"][j]["invariant_bit"], "local invariant bit", 0, 1))
        normalized = [b ^ bits[0] for b in bits[1:]]
        result.append({"p": p, "bits": normalized,
                       "nonzero_labels": [label for label, bit in zip(LABELS[1:], normalized) if bit]})
    return result


def check_full_conjugation(k, models):
    require(len(models) == 2, "both complete evaluated models")
    same([m["model"] for m in models], [0, 1], "full model order")
    same(models[0]["differences"], models[1]["differences"], "complete local-difference conjugation")
    require(len(models[0]["points"]) == len(models[1]["points"]) == 5, "all conjugate points")
    for a, b in zip(models[0]["points"], models[1]["points"]):
        same(a["label"], b["label"], "conjugate physical label")
        for field in ("coordinates", "diagonal", "quaternion"):
            require([k.conjugate(k.decode(x)) for x in a[field]] == [k.decode(x) for x in b[field]],
                    "complete " + field + " conjugation")
        for field in ("matrix_rows", "congruence_rows"):
            ma, mb = decode_matrix(k, a[field], 4), decode_matrix(k, b[field], 4)
            require([[k.conjugate(x) for x in row] for row in ma] == mb,
                    "complete " + field + " conjugation")
        require(k.conjugate(k.decode(a["congruence_determinant"])) == k.decode(b["congruence_determinant"]),
                "signed congruence determinant conjugation")
        for pa, pb in zip(a["places"], b["places"]):
            same(pa["p"], pb["p"], "fixed conjugation-stable place")
            same(pa["hilbert_sign"], pb["hilbert_sign"], "Hilbert invariant conjugation")
            same(pa["invariant_bit"], pb["invariant_bit"], "invariant bit conjugation")
            for va, vb in zip(pa["parameters"], pb["parameters"]):
                same(va["valuation"], vb["valuation"], "conjugate valuations")
                expected = k.conjugate(k.decode(va["unit"]))
                if pa["p"] == 7 and va["valuation"] % 2:
                    expected = k.neg(expected)
                require(expected == k.decode(vb["unit"]), "correct conjugate normalized uniformizer sign")


def reconstruct(metadata, stage):
    require(stage in ("pilot", "full"), "fixed pilot/full stage")
    k = Quadratic(metadata["bit_limit"])
    matrices, points = decoded_inputs(k, metadata["sources"])
    models = []
    for i in ([0] if stage == "pilot" else [0, 1]):
        records = [point_record(k, matrices[i], point, label) for point, label in zip(points[i], LABELS)]
        models.append({"model": i, "points": records, "differences": differences(records)})
    if stage == "full":
        check_full_conjugation(k, models)
    return {"schema": "t275-conic-local-pairing-v1", "stage": stage,
            "input_sha256": metadata["input_sha256"],
            "source_certificates": copy.deepcopy(metadata["sources"]), "models": models}


def pilot_projection(full):
    same(full["schema"], "t275-conic-local-pairing-v1", "projection schema")
    same(full["stage"], "full", "projection stage")
    require(len(full["models"]) == 2, "whole full model inventory")
    result = copy.deepcopy(full)
    result["stage"], result["models"] = "pilot", result["models"][:1]
    return result


def verify_pilot_projection(full, pilot):
    same(pilot_projection(full), pilot, "ENTIRE full-to-pilot projection")


def compare_persisted(output, expected, candidate_raw):
    raw = canonical(expected)
    (output / "certificate.json").write_bytes(raw)
    require(raw == candidate_raw, "ENTIRE canonical typed certificate byte equality")
    return {"bytes": len(raw), "sha256": digest(raw)}


PACKAGE = "artifacts/m2/t275-conic-local-pairing-v1"
OLD = "artifacts/m2/t274-octad-cup-obstruction-v1"
INPUT_HASH = "1b0d9588b2cdaa43e2c55545a75615e316ad8ddf15d1e71a407fcfebcd680046"
CLAIMS_HASH = "03bff7d0d288b75cfbd5d42134be57bb8d561296a97859608a9876c4385cbd15"
OLD_CLAIMS_HASH = "b9d1b9a1e00003b7ad7c71e3435f72eff5e13b2b0f3cd052915d1a66abe8aad4"
OLD_PINS_HASH = "c24da54dc3b596fae2eeddb963416474b95cc3b0257065df943dcc7bb24e0008"
SOURCE_BINDINGS = {
    "octad": ("artifacts/m2/t269-actual-octad-fields-v1/runs/v2/full-checker/output/certificate.json",
              277829, "66cecd68dde2c8c7287ad1aeead5ddc23be39763c252fb0af68c668346516b99"),
    "infinity": ("artifacts/m2/t241-infinity-basepoints-v1/runs/v1/full-checker/certificate.json",
                 59113, "728a753caff68320d3900f745e29b5483c0c0d20b21900380d0cfcb2353c100c"),
    "zero": ("artifacts/m2/t250-canonical-zero-points-v1/runs/v1/checker/certificate.json",
             172990, "13adcefd332ca4ae25303f653c263520287c94a4bebfb726afe80aead079a090"),
    "remaining": ("artifacts/m2/t253-remaining-boundary-points-v1/runs/v1/checker/certificate.json",
                  762956, "d40866c7f4674006816fa2d1edf171207d22a4f2d860658a509c1a55da59e02f")}


def read_bound(path, sha, size=None):
    raw = path.read_bytes()
    require(digest(raw) == sha, "file hash " + str(path))
    require(size is None or len(raw) == size, "file bytes " + str(path))
    return raw


def safe_path(root, name):
    require(type(name) is str, "bound path string")
    path = (root / name).resolve()
    require(path.is_relative_to(root), "input path outside repository")
    return path


def verify_pins(root, pins, required, inherited):
    require(type(pins) is list, "pin inventory")
    by_path = {}
    for row in pins:
        keys(row, ("path", "sha256", "bytes"), "complete three-key pin")
        path = safe_path(root, row["path"])
        require(row["path"] not in by_path, "duplicate input pin")
        require(type(row["sha256"]) is str, "pin hash string")
        read_bound(path, row["sha256"], integer(row["bytes"], "pin byte count", 0))
        by_path[row["path"]] = row
    require(set(required).issubset(by_path), "required direct/current-ledger bindings")
    for row in inherited:
        require(row["path"] in by_path, "missing inherited pin")
        same(by_path[row["path"]], row, "whole inherited pin identity")
    return by_path


def verify_claims(claims, inherited, ids):
    require(type(claims) is list and type(inherited) is list, "complete claim ledgers")
    same(claims[:-1], inherited, "ALL whole inherited statement/scope records")
    same([row["id"] for row in claims], ids, "entire fixed claim inventory")
    for row in claims:
        require(type(row["statement"]) is str and row["statement"] and
                type(row["scope"]) is str and row["scope"], "whole nonempty statement and scope")


def load_inputs(input_path):
    """Metadata-only API: no K arithmetic, matrix evaluation or local symbols.

    Returns raw source objects, hashes, counts and the fixed coordinate cap.
    Extra valid pins are permitted; no hardcoded total pin count is used.
    """
    path = Path(input_path).resolve()
    root = path.parents[3]
    require(path == root / PACKAGE / "input.json", "fixed actual input path")
    raw = read_bound(path, INPUT_HASH)
    fixed = parse_json(raw)
    expected = {"coordinate_bit_limit": 65536, "field_square": -7,
                "labels": LABELS, "models": [0, 1], "places": [5, 7],
                "schema": "t275-conic-local-pairing-input-v1"}
    expected.update({"source_" + name: row[0] for name, row in SOURCE_BINDINGS.items()})
    same(fixed, expected, "literal complete fixed input")
    inherited = parse_json(read_bound(root / OLD / "input-pins.json", OLD_PINS_HASH))
    pins = parse_json((root / PACKAGE / "input-pins.json").read_bytes())
    required = {row[0] for row in SOURCE_BINDINGS.values()} | {PACKAGE + "/accepted-inputs.json"}
    required.update(OLD + "/" + n for n in (
        "SHA256SUMS", "accepted-inputs.json", "final-review.md", "input-pins.json", "manifest.json",
        "proof.md", "result.json", "root-verification.json", "scope-e1.txt",
        "source-applicability.md", "sources/live-check.json", "statement-e1.txt"))
    verify_pins(root, pins, required, inherited)
    claims = parse_json(read_bound(root / PACKAGE / "accepted-inputs.json", CLAIMS_HASH))
    prior_claims = parse_json(read_bound(root / OLD / "accepted-inputs.json", OLD_CLAIMS_HASH))
    verify_claims(claims, prior_claims, list(range(270, 307)) + list(range(312, 321)) + list(range(324, 341)))
    sources = {name: parse_json(read_bound(root / row[0], row[2], row[1]))
               for name, row in SOURCE_BINDINGS.items()}
    return {"sources": sources, "input_sha256": digest(raw), "bit_limit": 65536,
            "claim_count": len(claims), "pin_count": len(pins)}


def toy_metadata(constant=False):
    """Unrelated hand rank-three linear forms and five literal points.

    These exercise the full finite reconstruction, not the actual quartic or
    its geometric Brauer interpretation. They read no files or target data.
    """
    k = Quadratic(256)
    linear = [[[k.zero] * 3 for _ in range(4)] for _ in range(4)]
    linear[0][0] = [k.one, k.zero, k.zero]
    linear[1][1] = [k.neg(k.delta), k.zero if constant else k.value(-1), k.zero]
    linear[2][2] = [k.value(-5), k.zero, k.zero if constant else k.value(-1)]
    points = [[k.one, k.zero, k.zero], [k.one, k.one, k.zero],
              [k.one, k.delta, k.one], [k.one, k.value(-1), k.value(2)],
              [k.one, k.value(1, 1), k.value(-1)]]
    sources = {name: {"models": [], "unrelated_entire_source": {"retained_zero": [0, 0]}}
               for name in ("octad", "infinity", "zero", "remaining")}
    for i in (0, 1):
        convert = (lambda x: x) if i == 0 else k.conjugate
        matrix = [[[k.encode(convert(x)) for x in c] for c in row] for row in linear]
        pp = [[k.encode(convert(x)) for x in p] for p in points]
        sources["octad"]["models"].append({"index": i, "matrix": matrix})
        sources["infinity"]["models"].append({"index": i, "point": pp[0]})
        sources["zero"]["models"].append({"index": i, "point": pp[1]})
        sources["remaining"]["models"].append({"index": i, "R": {"point": pp[2]},
            "infinity7": [{"point": pp[3]}, {"point": pp[4]}],
            "known_points": [{"label": "P", "point": pp[1]}, {"label": "W", "point": pp[0]}]})
    return {"sources": sources, "input_sha256": "unrelated-hand-linear-forms",
            "bit_limit": 256, "claim_count": 0, "pin_count": 0}


def determinant_reference(k, rows):
    require(1 <= len(rows) <= 4, "bounded reference determinant")
    result = k.zero
    for perm in itertools.permutations(range(len(rows))):
        parity = sum(perm[i] > perm[j] for i in range(len(rows)) for j in range(i + 1, len(rows))) % 2
        term = k.one
        for i, j in enumerate(perm):
            term = k.mul(term, rows[i][j])
        result = k.add(result, k.neg(term) if parity else term)
    return result


def self_test(output):
    records = []

    def positive(name, fn):
        fn()
        records.append({"name": name, "kind": "positive", "status": "PASS"})

    def reject(name, fn, mechanism="arithmetic_or_binding"):
        try:
            fn()
        except (Invalid, ValueError, TypeError, KeyError, IndexError, ZeroDivisionError) as exc:
            records.append({"name": name, "kind": "rejection", "status": "PASS",
                            "mechanism": mechanism, "reason": str(exc)})
        else:
            raise Invalid("negative control accepted: " + name)

    k = Quadratic(256)
    raw = [[0, 1, 0, 1], [1, 0, 0, 0], [0, 0, 2, 0], [1, 0, 0, 0]]
    a = [[k.value(x) for x in r] for r in raw]
    t, det, diag, quat = diagonalize(k, a)

    def congruence_reference():
        expected_t = [[0, 1, Q(1, 2), 0], [0, 1, Q(-1, 2), -1],
                      [1, 0, 0, 0], [0, 0, 0, 1]]
        require(t == [[k.value(x) for x in r] for r in expected_t],
                "hand deterministic offdiagonal pivot congruence")
        require(diag == [k.value(2), k.value(2), k.value(Q(-1, 2)), k.zero], "hand complete diagonal")
        require(det == k.value(-1) and quat == [k.value(-4), k.one], "signed determinant and Clifford convention")
        require([r[3] for r in t] == [k.zero, k.value(-1), k.zero, k.one], "non-coordinate radical")
        require(determinant_reference(k, t) == det, "independent Leibniz determinant")
    positive("full rank-three hand form, offdiagonal pivot and nonstandard radical", congruence_reference)
    for rank in (0, 1, 2, 4):
        bad = [[k.one if i == j and i < rank else k.zero for j in range(4)] for i in range(4)]
        reject("rank " + str(rank) + " is not rank three", lambda bad=bad: diagonalize(k, bad))
    broken = copy.deepcopy(a)
    broken[0][1] = k.value(2)
    reject("nonsymmetric evaluated matrix", lambda: diagonalize(k, broken))
    broken_t = copy.deepcopy(t)
    broken_t[0][0] = k.one
    reject("full congruence corrupted", lambda: check_congruence(k, a, broken_t, diag))
    broken_d = diag[:]
    broken_d[2] = k.neg(broken_d[2])
    reject("wrong quotient diagonal sign", lambda: check_congruence(k, a, t, broken_d))
    singular_t = copy.deepcopy(t)
    for row in singular_t:
        row[3] = k.zero
    reject("radical column lost from full basis", lambda: check_congruence(k, a, singular_t, diag))
    reject("similarity substituted for congruence", lambda: require(matmul(k, matmul(k, t, a), t) ==
                                                                  matmul(k, matmul(k, transpose(t), a), t),
                                                                  "congruence needs transpose on the left"))
    positive("pair determinant agrees with independent small reference",
             lambda: require(k.determinant([[k.delta, k.one], [k.value(2), k.value(1, 1)]]) ==
                             determinant_reference(k, [[k.delta, k.one], [k.value(2), k.value(1, 1)]]),
                             "quadratic determinant reference"))

    metadata = toy_metadata()
    full, pilot = reconstruct(metadata, "full"), reconstruct(metadata, "pilot")
    def full_reference():
        require(len(full["models"]) == 2 and all(len(m["points"]) == 5 for m in full["models"]),
                "whole two-by-five census")
        for m in full["models"]:
            require(all(len(r["places"]) == 2 for r in m["points"]) and
                    len(m["differences"]) == 2 and all(len(r["bits"]) == 4 for r in m["differences"]),
                    "all twenty symbols and sixteen differences")
        w = full["models"][0]["points"][0]
        require([k.decode(q) for q in w["quaternion"]] == [k.delta, k.value(5)], "hand Clifford parameters")
        require([p["hilbert_sign"] for p in w["places"]] == [-1, -1], "hand nonzero basepoint invariants")
        require(full["models"][0]["differences"][0]["bits"][1] == 1 and
                full["models"][0]["differences"][1]["bits"][0] == 1, "hand normalized nonzero entries")
        same(full["source_certificates"], metadata["sources"], "all whole source objects retained")
        verify_pilot_projection(full, pilot)
    positive("complete unrelated endpoint through actual reconstruction and full pilot projection", full_reference)
    zeros = reconstruct(toy_metadata(constant=True), "full")
    positive("complete all-zero difference table is a valid outcome",
             lambda: require(all(row["bits"] == [0] * 4 and row["nonzero_labels"] == []
                                 for model in zeros["models"] for row in model["differences"]),
                             "no favorable obstruction assumed"))
    matrices, points = decoded_inputs(k, metadata["sources"])
    scale = k.value(0, Q(1, 5))
    scaled = point_record(k, matrices[0], [k.mul(scale, x) for x in points[0][0]], "W")
    original = full["models"][0]["points"][0]
    positive("actual projective scaling changes coefficients but preserves the two symbols",
             lambda: require([p["hilbert_sign"] for p in scaled["places"]] == [-1, -1] and
                             [k.decode(x) for x in scaled["quaternion"]] ==
                             [k.mul(k.mul(scale, scale), k.decode(x)) for x in original["quaternion"]] and
                             scaled["matrix_rows"] != original["matrix_rows"], "projective scaling square class"))
    square = k.power(k.value(Q(1, 7), Q(1, 7)), 2)
    positive("square factors in either quaternion parameter preserve local symbols",
             lambda: require(all(hilbert(k, k.mul(k.delta, square), k.value(5), p)["hilbert_sign"] == -1 and
                                 hilbert(k, k.delta, k.mul(k.value(5), square), p)["hilbert_sign"] == -1
                                 for p in (5, 7)), "square-factor invariance"))

    squares = {tuple(residue_mul5(list(x), list(x))) for x in itertools.product(range(5), repeat=2)}
    def finite_field_reference():
        for r in itertools.product(range(5), repeat=2):
            if any(r):
                parameter = local_parameter(k, k.value(*r), 5)
                require(parameter["residue"] == list(r) and parameter["character"] == (1 if r in squares else -1),
                        "every F25 unit against direct square enumeration")
        require(local_parameter(k, k.delta, 5)["character"] == -1, "genuine F25 nonsquare")
        require(local_parameter(k, k.value(2), 5)["character"] == 1 and pow(2, 2, 5) == 4,
                "prime-field nonsquare becomes square in degree two")
    positive("complete F25 square census with nonsquares and outside-F5 square roots", finite_field_reference)

    def valuation_reference():
        p5 = local_parameter(k, k.value(0, Q(1, 25)), 5)
        require(p5["valuation"] == -2 and k.decode(p5["unit"]) == k.delta and
                p5["residue"] == [0, 1] and p5["character"] == -1, "fractional inert unit")
        p7 = local_parameter(k, k.value(0, Q(1, 49)), 7)
        require(p7["valuation"] == -3 and k.decode(p7["unit"]) == k.one and
                p7["residue"] == [1] and p7["character"] == 1, "negative ramified valuation")
        other = local_parameter(k, k.value(0, Q(-1, 49)), 7)
        require(other["valuation"] == -3 and k.decode(other["unit"]) == k.value(-1) and
                other["character"] == -1, "conjugate uniformizer sign")
        mixed = local_parameter(k, k.value(7, 1), 7)
        require(mixed["valuation"] == 1 and k.decode(mixed["unit"]) == k.value(1, -1),
                "ramified coefficient weights two and two-plus-one")
        require(hilbert(k, k.delta, k.delta, 7)["hilbert_sign"] == -1 and
                hilbert(k, k.value(0, Q(1, 49)), k.value(3), 7)["hilbert_sign"] == -1 and
                hilbert(k, k.value(0, Q(1, 25)), k.value(5), 5)["hilbert_sign"] == -1,
                "exact Hilbert signs for odd and negative exponents")
    positive("fractional and negative valuations, ramified signs, conjugate uniformizers", valuation_reference)
    reject("zero local parameter", lambda: local_parameter(k, k.zero, 5))
    reject("unsupported place", lambda: hilbert(k, k.one, k.one, 3))
    reject("nonintegral residue coefficient", lambda: rational_residue(Q(1, 5), 5))
    reject("zero negative quadratic power", lambda: k.power(k.zero, -1))

    def constant_twist_reference():
        shifted = copy.deepcopy(full["models"][0]["points"])
        for row in shifted:
            for place in row["places"]:
                place["hilbert_sign"] *= -1
                place["invariant_bit"] ^= 1
        same(differences(shifted), full["models"][0]["differences"], "constant Brauer twist cancellation")
    positive("constant twist cancels against a nonzero W invariant", constant_twist_reference)
    bad_points = copy.deepcopy(full["models"][0]["points"])
    bad_points.pop()
    reject("omitted physical point", lambda: differences(bad_points))
    bad_points = copy.deepcopy(full["models"][0]["points"])
    bad_points[1]["places"].pop()
    reject("omitted local place", lambda: differences(bad_points))
    bad_points = copy.deepcopy(full["models"][0]["points"])
    bad_points[1]["label"] = "R"
    reject("wrong point label", lambda: differences(bad_points))
    bad_model = copy.deepcopy(full["models"])
    bad_model[1]["points"][0]["places"][1]["parameters"][0]["unit"] = original["places"][1]["parameters"][0]["unit"]
    reject("ignore ramified conjugate unit sign", lambda: check_full_conjugation(k, bad_model))
    reject("omit complete model", lambda: check_full_conjugation(k, full["models"][:1]))
    bad_source = copy.deepcopy(metadata)
    bad_source["sources"]["remaining"]["models"][0]["known_points"].reverse()
    reject("wrong physical known-point association", lambda: reconstruct(bad_source, "pilot"))
    bad_source = copy.deepcopy(metadata)
    bad_source["sources"]["zero"]["models"][1]["point"][1] = k.encode(k.delta)
    reject("wrong own conjugate source point", lambda: reconstruct(bad_source, "full"))
    bad_source = copy.deepcopy(metadata)
    bad_source["sources"]["octad"]["models"][1]["matrix"][1][1][0] = k.encode(k.value(1, 1))
    reject("wrong own conjugate matrix coefficient", lambda: reconstruct(bad_source, "full"))
    bad_pilot = copy.deepcopy(pilot)
    bad_pilot["source_certificates"]["zero"]["unrelated_entire_source"]["retained_zero"][0] = 1
    reject("changed nested whole pilot source", lambda: verify_pilot_projection(full, bad_pilot))

    comparisons = output / "whole-comparison"
    comparisons.mkdir()
    positive("complete expected certificate persisted before byte comparison",
             lambda: compare_persisted(comparisons, full, canonical(full)))
    (output / "pilot-certificate.json").write_bytes(canonical(pilot))
    (output / "zero-differences-certificate.json").write_bytes(canonical(zeros))
    mutations = []
    def mutation(name, change):
        altered = copy.deepcopy(full)
        change(altered)
        require(canonical(altered) != canonical(full), "mutation must actually alter bytes")
        mutations.append({"name": name, "candidate_sha256": digest(canonical(altered))})
        reject(name, lambda: compare_persisted(comparisons, full, canonical(altered)), "whole_reconstruction_bytes")
    def first(c):
        return c["models"][0]["points"][0]
    mutation("corrupt evaluated matrix", lambda c: first(c)["matrix_rows"][0].__setitem__(0, k.encode(k.value(2)) ))
    mutation("corrupt complete congruence", lambda c: first(c)["congruence_rows"][0].__setitem__(0, k.encode(k.value(-1))))
    mutation("wrong signed congruence determinant", lambda c: first(c).update(congruence_determinant=k.encode(k.value(-1))))
    mutation("wrong even-Clifford sign", lambda c: first(c)["quaternion"].__setitem__(0, k.encode(k.neg(k.delta))))
    mutation("corrupt normalized local unit", lambda c: first(c)["places"][0]["parameters"][0].update(unit=k.encode(k.one)))
    mutation("replace F25 by F5 residue", lambda c: first(c)["places"][0]["parameters"][0].update(residue=[0]))
    mutation("wrong residue character", lambda c: first(c)["places"][0]["parameters"][0].update(character=1))
    mutation("wrong ramified valuation", lambda c: first(c)["places"][1]["parameters"][0].update(valuation=0))
    mutation("corrupt exact Hilbert sign", lambda c: first(c)["places"][1].update(hilbert_sign=1))
    mutation("corrupt normalized difference", lambda c: c["models"][0]["differences"][0]["bits"].__setitem__(0, 1))
    mutation("drop zero difference entry", lambda c: c["models"][0]["differences"][0]["bits"].pop())
    mutation("drop point from whole packet", lambda c: c["models"][0]["points"].pop())
    mutation("drop place from whole packet", lambda c: first(c)["places"].pop())
    mutation("drop model from whole packet", lambda c: c["models"].pop())
    mutation("alter whole retained source object", lambda c: c["source_certificates"]["zero"].update(unchecked=True))
    mutation("extra new certificate key", lambda c: c.update(extra=0))
    mutation("missing required certificate key", lambda c: c.pop("input_sha256"))
    mutation("boolean model index", lambda c: c["models"][0].update(model=False))
    mutation("float local valuation", lambda c: first(c)["places"][0]["parameters"][0].update(valuation=0.0))
    mutation("noncanonical rational coordinate", lambda c: first(c)["coordinates"][0].__setitem__(0, [2, 2]))
    reject("noncanonical JSON bytes", lambda: compare_persisted(comparisons, full, json.dumps(full).encode()), "whole_reconstruction_bytes")
    require((comparisons / "certificate.json").read_bytes() == canonical(full), "expected persists after all rejected candidates")

    binding = output / "binding-fixture"
    binding.mkdir()
    for name, raw in (("source", b"complete source\n"), ("ledger", b"complete ledger\n"), ("extra", b"extra\n")):
        (binding / name).write_bytes(raw)
    pins = [{"path": name, "sha256": digest((binding / name).read_bytes()), "bytes": len((binding / name).read_bytes())}
            for name in ("source", "ledger", "extra")]
    positive("complete inherited pins plus current ledger and reordered extra valid pin",
             lambda: verify_pins(binding, list(reversed(pins)), {"source", "ledger"}, pins[:1]))
    reject("missing ledger pin", lambda: verify_pins(binding, pins[:1], {"source", "ledger"}, pins[:1]))
    reject("missing inherited source pin", lambda: verify_pins(binding, pins[1:], {"ledger"}, pins[:1]))
    reject("duplicate pin", lambda: verify_pins(binding, pins + pins[:1], set(), []))
    bad_pins = copy.deepcopy(pins)
    bad_pins[0]["sha256"] = "0" * 64
    reject("tampered pin hash", lambda: verify_pins(binding, bad_pins, set(), []))
    bad_pins = copy.deepcopy(pins)
    bad_pins[0]["bytes"] += 1
    reject("tampered pin size", lambda: verify_pins(binding, bad_pins, set(), []))
    bad_pins = copy.deepcopy(pins)
    bad_pins[0]["bytes"] = True
    reject("boolean pin bytes", lambda: verify_pins(binding, bad_pins, set(), []))
    reject("escaping pin path", lambda: safe_path(binding, "../outside"))
    old = [{"id": 1, "statement": "whole old statement", "scope": "whole old scope"}]
    current = old + [{"id": 2, "statement": "new statement", "scope": "new scope"}]
    positive("whole inherited claim payload and new row", lambda: verify_claims(current, old, [1, 2]))
    changed = copy.deepcopy(current)
    changed[0]["scope"] = "narrow"
    reject("narrowed inherited whole scope", lambda: verify_claims(changed, old, [1, 2]))
    reject("boolean rational coordinate", lambda: k.decode([[True, 1], [0, 1]]))
    reject("unreduced rational coordinate", lambda: k.decode([[0, 2], [0, 1]]))
    reject("negative rational denominator", lambda: k.decode([[1, -2], [0, 1]]))
    reject("rational numerator bit cap", lambda: Quadratic(8).value(256))
    reject("rational product intermediate bit cap", lambda: Quadratic(8).mul((Q(16), Q(16)), (Q(16), Q(-16))))
    reject("zero quadratic inverse", lambda: k.inverse(k.zero))
    reject("duplicate JSON keys", lambda: parse_json(b'{"x":1,"x":2}'))
    reject("nonfinite JSON value", lambda: parse_json(b'{"x":Infinity}'))
    result = {"schema": "t275-independent-unrelated-controls-v1", "status": "PASS",
              "positive_groups": sum(r["kind"] == "positive" for r in records),
              "rejection_controls": sum(r["kind"] == "rejection" for r in records),
              "skipped": [], "records": records, "serialized_mutations": mutations,
              "full_reference_sha256": digest(canonical(full)), "target_data_read": False,
              "python": platform.python_version()}
    (output / "result.json").write_bytes(canonical(result))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input")
    parser.add_argument("--certificate")
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    output = Path(args.out_dir).resolve()
    output.mkdir(parents=True, exist_ok=False)
    try:
        if args.self_test:
            require(args.input is None and args.certificate is None, "generic/actual CLI separation")
            result = self_test(output)
            print(canonical({key: result[key] for key in ("status", "positive_groups", "rejection_controls", "skipped")}).decode(), end="")
            return 0
        require(args.input and args.certificate, "actual input and candidate certificate required")
        metadata = load_inputs(args.input)
        candidate_raw = Path(args.certificate).read_bytes()
        candidate = parse_json(candidate_raw)
        require(type(candidate) is dict, "candidate object")
        # Only the prescribed stage selects pilot/full. No candidate arithmetic
        # data enters reconstruction, which is persisted before the comparison.
        expected = reconstruct(metadata, candidate.get("stage"))
        binding = compare_persisted(output, expected, candidate_raw)
        result = {"schema": "t275-independent-verification-v1", "status": "PASS",
                  "stage": expected["stage"], "input_sha256": metadata["input_sha256"],
                  "certificate": binding, "checker_sha256": digest(Path(__file__).read_bytes()),
                  "claim_count": metadata["claim_count"], "pin_count": metadata["pin_count"],
                  "models": [m["model"] for m in expected["models"]],
                  "points_per_model": 5, "places_per_point": 2,
                  "comparison": "entire canonical bytes; expected certificate persisted first",
                  "arithmetic": "stdlib exact Fraction pairs, full congruences, elementary odd Hilbert formula",
                  "historical_arithmetic_replayed": False, "python": platform.python_version()}
        (output / "verification.json").write_bytes(canonical(result))
        print(canonical(result).decode(), end="")
        return 0
    except (Invalid, ValueError, TypeError, KeyError, IndexError, ZeroDivisionError, OSError) as exc:
        failure = {"schema": "t275-checker-failure-v1", "status": "ERROR", "error": str(exc),
                   "checker_sha256": digest(Path(__file__).read_bytes())}
        (output / "failure.json").write_bytes(canonical(failure))
        print(str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
