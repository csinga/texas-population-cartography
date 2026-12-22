# Population map design in Texas

Texas, USA · Cartographic study

What changes when the same map uses residents per unit of land instead of total population?

This illustrative Texas graphic explores color, road overlays and the placement of settlement labels. Some city labels are duplicated or misplaced, so I retain it as a design study only. The accompanying code checks repeated labels and calculates density from polygon area on an independent example.

[![Illustrative Texas graphic with a warm-to-cool palette and unverified place labels](https://csinga.github.io/previews/us-population.jpg)](https://csinga.github.io/media/us-population.jpg)

[Portfolio study](https://csinga.github.io/projects/texas/) · [Plate 1](https://csinga.github.io/media/us-population.jpg)

## Reproducible example

The map above comes from my portfolio. I wrote the Python example below with synthetic inputs to make the method inspectable. Its output describes the sample only.

Zone A has more residents than B, yet B is more than twelve times as dense. Two zones use the same display label.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python density.py
python density.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](density.py) · [Tests](test_density.py)

## How it works

Rows contain an ID, label, residents and land area in square kilometres. Interval boundaries are inclusive on the lower end. The program reports repeated normalized labels, retains missing population separately, and computes the overall density using total observed population divided by its matching land area.

## Interpretation and limits

The source artwork has geographic label issues. Use verified boundaries and gazetteer coordinates before publication as a geographic reference. The duplicate check is a review aid and cannot verify label placement.

Author · Cedric Singa
