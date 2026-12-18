"""Compute center spacing between two separate round holes. No network or file I/O."""

from argparse import ArgumentParser, ArgumentTypeError
from decimal import Decimal
import re


def measure(value):
    """Bound input length and precision to keep decimal arithmetic exact."""
    if not re.fullmatch(r"(?:[0-9]{1,9}(?:\.[0-9]{1,9})?|\.[0-9]{1,9})", value):
        raise ArgumentTypeError("Use a nonnegative decimal with up to nine places.")
    return Decimal(value)


def fmt(x):
    value = format(x, "f")
    return value.rstrip("0").rstrip(".") if "." in value else value


def main(argv=None):
    parser = ArgumentParser(description=__doc__, allow_abbrev=False)
    spans = parser.add_mutually_exclusive_group(required=True)
    spans.add_argument("--outside", type=measure, help="Across the two far edges")
    spans.add_argument("--inside", type=measure, help="Gap between the two near edges")
    parser.add_argument("--diameters", type=measure, nargs=2, required=True, metavar=("D1", "D2"))
    parser.add_argument("--unit", choices=("mm", "in"), required=True, help="Units for every input")
    parser.add_argument("--target", type=measure, help="Desired center distance")
    parser.add_argument("--tolerance", type=measure, help="Maximum absolute difference from target")
    args = parser.parse_args(argv)

    if min(args.diameters) <= 0:
        parser.error("Each diameter must be greater than zero.")
    radii = sum(args.diameters) / 2
    centers = args.outside - radii if args.outside is not None else args.inside + radii
    if centers <= radii:
        parser.error("Holes touch or overlap. Check the diameter and edges you measured.")
    if (args.target is None) != (args.tolerance is None):
        parser.error("Use --target and --tolerance together.")
    if args.target is not None and args.target <= radii:
        parser.error("Target center distance must leave a positive gap between the holes.")

    unit = args.unit
    converted = f" ({fmt(centers * Decimal('25.4'))} mm)" if unit == "in" else ""
    print(f"Center spacing = {fmt(centers)} {unit}{converted}")
    print(f"Outside span = {fmt(centers + radii)} {unit}")
    print(f"Inside gap = {fmt(centers - radii)} {unit}")
    if args.target is not None:
        difference = abs(centers - args.target)
        matches = difference <= args.tolerance
        print(f"Absolute difference = {fmt(difference)} {unit}")
        print("Within the supplied tolerance." if matches else "Outside the supplied tolerance.")
        return 0 if matches else 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
