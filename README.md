# Partvo · Turn a measured idea into a CAD brief

Use this free, MIT-licensed skill to describe a replacement part, check dimensions and decide what to test before you print. It also works for sculptures, assemblies and other 3D designs. Bring your own CAD tools or use [Partvo Studio](https://app.partvo.com/studio) for hosted generation.

**[Calculate mounting hole spacing](https://partvo.com/mounting-plate-hole-spacing)** · [Inspect a STEP and STL example](https://partvo.com/agent-mounting-plate-example) · [See hosted pricing](https://partvo.com/pricing)

## Start with a real measurement

A caliper reads 74 mm across the far edges of two 4 mm holes. How far apart are their centers? Subtract both radii. The answer is 70 mm. If the reading was the gap **between the near edges**, add the radii instead. Mixing up the two measurements changes the answer by 8 mm.

Use Python 3.10 or newer for this optional local check. Run it from this directory. It requires no account, network connection or extra packages.

```sh
python3 scripts/hole_spacing.py --outside 74 --diameters 4 4 --unit mm
```

Read [the measurement guide](references/measurement-and-fit.md) for unequal diameters, an example in inches and a second check. The tool can compare your result against a target and tolerance. It cannot certify the finished part.

## Copy this brief and change the measurements

> Make a rectangular plate for a noncritical indoor fixture with overall width 90 mm, overall depth 50 mm and overall height 5 mm. Looking at the top with the long side horizontal, use the lower left corner as (0, 0). Four 4 mm through holes have centers at (10, 10), (80, 10), (10, 40) and (80, 40) mm. Keep the holes cylindrical. I need a STEP file for inspection and an STL for a test print. Check the 70 × 30 mm spacing first. I still need to measure screw clearance before printing.

In [Studio](https://app.partvo.com/studio), paste this into **Your idea**, then open **Size settings**. Enter Width 90 mm, Depth 50 mm and Height 5 mm for this example. Pasting the brief alone leaves those fields unchanged. Check the concept size before selecting **Generate**, which can spend credits immediately.

[Download the published sample](https://partvo.com/examples/agent-mounting-plate/example-files.zip) and run the following from the skill directory with the path to the ZIP. There is no need to unpack it.

```sh
python3 scripts/check_sample.py example-files.zip
```

The check verifies the exact archive, the STEP cylinder centers and diameters, and the STL bounds and edge counts. Expect 90 × 50 × 5 mm and four 4 mm holes. The STEP coordinates use the center of the plate as the origin. Adding (45, 25) maps them to the corner used in the brief. This sample came from a local Partvo integration pilot. No physical fit test was performed.

For a broken part, add a photo of both mating surfaces, the available clearance, the direction of the load and a concrete pass condition. A small test strip with both holes can reveal a spacing error before you print the whole plate. See the [example project record](references/design-spec.md).

## Use the skill

1. Open [SKILL.md](SKILL.md) or copy the whole directory into your agent's supported skills folder as `partvo-idea-to-part`. Keep `references/` and `scripts/` with it. You can also [download the skill ZIP](https://partvo.com/downloads/partvo-idea-to-part.zip).
2. Share your goal and the dimensions you know. Ask the agent to mark guesses, measurements and open questions separately. [Choose the right questions for your shape](references/design-types.md).
3. Use your own CAD workflow or paste your brief into [Partvo Studio](https://app.partvo.com/studio). Developers can use the [authenticated REST and MCP interfaces](https://partvo.com/developers). This package contains no credentials or connected CAD engine.
4. Review the exported dimensions, [material choice](references/material-selection.md) and [printing plan](references/printing-and-delivery.md). Confirm fit on a test piece before committing to a full print.

## What costs money?

The skill and local checks are free. Other tools you choose can have separate costs.

Partvo's hosted plan gives new subscribers 10 million credits for **$3 in the first month, then $10 per month until canceled**, plus applicable tax. Monthly credits expire at renewal. Optional extra credits start at $5 for 5 million, carry forward and receive a 10% discount on top-ups above $20. Usage varies and can consume credits even when no file is produced. [Review the current terms and price](https://app.partvo.com/pricing) before paying.

A validated design may include STEP, STL or a DXF cutting outline. DXF needs separate CAM review. Import currently requires a byte-identical prior Partvo export. [Check current capabilities](https://app.partvo.com/api/v1/capabilities). Partvo does not currently offer managed printing or delivery.

The [MIT license](LICENSE) covers this skill package. Preserve its license notice when redistributing it. Partvo can make mistakes. Always verify results.
