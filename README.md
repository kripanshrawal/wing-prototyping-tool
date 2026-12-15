# Wing Prototyping Tool

A Python tool for preliminary wing sizing. Give it your aircraft's requirements and it returns baseline wing geometry and aerodynamic numbers, as a starting point for detailed analysis in XFLR5 instead of designing a wing from scratch.

It is part of an ongoing independent project on flapping-wing, biomimetic UAVs.

## Inputs

| Input | Unit |
| --- | --- |
| Maximum takeoff weight (MTOW) | kg |
| Stall (minimum flying) speed | m/s |
| Cruise speed | m/s |
| Airfoil maximum lift coefficient | – |
| Aspect ratio | – |
| Taper ratio (0 to 1) | – |
| Air density (optional, default 1.225) | kg/m³ |
| Gravitational acceleration (optional, default 9.81) | m/s² |
| Dynamic viscosity of air (optional, default 1.81e-5) | Pa·s |

## Outputs

- Wing area, wingspan and mean chord
- Root and tip chords and mean aerodynamic chord (MAC)
- Wing loading
- Cruise lift coefficient, with a warning when it is very low or very high
- Reynolds numbers at the root, tip and MAC, at stall and cruise speed

## How it works

The wing area is sized so the wing reaches its maximum lift coefficient at stall speed:

S = 2·MTOW·g / (ρ·V_stall²·CL_max)

Span comes from the aspect ratio (b = √(AR·S)), the root and tip chords from a linear taper, and the MAC from the standard trapezoidal-wing formula. Reynolds numbers use Re = ρ·V·c/μ.

## Usage

Requires Python 3 and no extra packages.

```
python wing_prototyping_tool.py
```

Then answer the prompts.

## Limitations

These are steady, fixed-wing estimates. They do not model the unsteady aerodynamics of flapping flight, so they are a baseline to refine, not a final design.

## Planned

- An optimizer that searches the design space for a given mission
- A machine-learning wing design module
