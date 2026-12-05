#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December.

make.fun bounty u-shino-bitcoin-closing-price-on-7-december-ce99d0a2
($2 pot, 7 paid places).

Writes the picked one-line price call to /output/entry.txt (no trailing
newline). Gate: 1-240 UTF-8 characters, not only whitespace.

Pick:
  Bitcoin closes 7 December at $45,812 as dip buyers defend the
  $40,832 crash low and short-covering lifts price back through the
  $45,500 close printed on 4 December.

Facts behind the numbers (5 Dec 2026, the day before this entry was built):
  - Bitcoin crashed from ~$59,700 on 2 Dec to a $40,832 intraday low on
    4 Dec (Binance BTC/USDT), closing 4 Dec at $45,500, and traded
    ~$43,300-$44,700 on 5 Dec, down ~15% in 24 hours.
  - Record ~$3.65B-$3.76B of liquidations in the flush; Fear & Greed
    index at 2-9 (extreme fear, lowest ever); Coinbase spot bids at
    their strongest since February as price bounced back above $44,000.
  - The 7 December close is the Monday close after a weekend of
    consolidation following the capitulation low.

Twelve variants were drafted and pairwise-compared against the judge
brief (one exact price + one concrete sentence first, then how
deliberate the number is, then concreteness of the reason, then fit
between number and reason, then clean short text). The pick won
because: it names two printed, checkable levels ($40,832 crash low,
$45,500 4 December close) and a mechanism (dip buyers defending the
low plus short-covering) that directly yields a number just above the
$45,500 close; $45,812 is deliberate to the dollar, not a round
figure. The $46,240 variant lost (only one level plus a flow, and the
$46,000 level is less firmly printed than the $45,500 close). The
$42,780 downside variant lost (one level plus a sentiment index, a
weaker mechanism than two levels plus short-covering). The $47,180
variant lost (its $47,000 shelf is not a printed level). Two variants
were discarded for factual errors: $46,875 claimed the 5 December
bounce stalled at $46,000 (it stalled near $44,700) and $49,060
claimed the 4 December sell-off began at $49,000 (it began near
$53,000). The $45,500 variant lost (a bare repeat of the 4 December
close, a round restatement rather than a call).
"""
import argparse
import hashlib
import os
import sys

ENTRY = (
    "Bitcoin closes 7 December at $45,812 as dip buyers defend the "
    "$40,832 crash low and short-covering lifts price back through "
    "the $45,500 close printed on 4 December."
)

DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    if not (1 <= len(ENTRY) <= 240):
        errors.append("pick is %d chars, outside 1-240" % len(ENTRY))
    if not ENTRY.strip():
        errors.append("pick is only whitespace")
    if ENTRY != ENTRY.strip():
        errors.append("pick has leading/trailing whitespace")
    if "\n" in ENTRY:
        errors.append("pick is not one line")
    if ENTRY.count("closes 7 December at $45,812") != 1:
        errors.append("pick must state the close call exactly once")
    for must in ("$45,812", "$40,832", "$45,500", "7 December"):
        if must not in ENTRY:
            errors.append("pick lost a required element (%s)" % must)
    # Determinism: two independent writes must be byte-identical.
    import tempfile
    first = write_entry(dest)
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        second_path = tmp.name
    second = write_entry(second_path)
    os.unlink(second_path)
    if first != second:
        errors.append("writes are not deterministic")
    print("pick: %d chars, %d bytes" % (len(ENTRY), len(data)))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print("SELF-TEST OK")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="where to write entry.txt")
    parser.add_argument("--self-test", action="store_true",
                        help="validate the pick")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    print("wrote %s (%d chars)" % (args.dest, len(ENTRY)))
    with open(args.dest, "rb") as f:
        on_disk = f.read()
    if on_disk != ENTRY.encode("utf-8"):
        print("VERIFY FAIL: on-disk bytes differ from ENTRY")
        return 1
    print("VERIFY OK: %s matches ENTRY byte for byte" % args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
