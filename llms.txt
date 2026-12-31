# Building Envelope Heat Loss

Estimate how much heat a building loses or gains through each surface and through air leaks.

**Created and owned by Shoukhin.** Python 3.10 or later, standard library only. Works offline.

Where does the heat get in, or the warmth get out? Give the area and U-value of each surface, and see which one to improve first.

    python tool.py example.json

The example is a home at 26 °C on a 36 °C day:

```json
{
  "heat_flow": "into the building",
  "total_watts": 5790,
  "kwh_per_day": 138.96,
  "watts_per_degree": 579,
  "parts": [
    {
      "name": "walls",
      "watts": 2200,
      "share_percent": 38
    },
    {
      "name": "roof",
      "watts": 2000,
      "share_percent": 34.5
    },
    {
      "name": "windows",
      "watts": 798,
      "share_percent": 13.8
    },
    {
      "name": "air leaks",
      "watts": 792,
      "share_percent": 13.7
    }
  ]
}
```

## The file

```json
{
  "inside_c": 26,
  "outside_c": 36,
  "surfaces": {
    "roof": {
      "area_m2": 80,
      "u_value": 2.5
    },
    "walls": {
      "area_m2": 110,
      "u_value": 2.0
    },
    "windows": {
      "area_m2": 14,
      "u_value": 5.7
    }
  },
  "air": {
    "volume_m3": 240,
    "changes_per_hour": 1
  }
}
```

- `u_value` is in W/(m² K). A lower number means better insulation. Take it from a product sheet or your building code.
- `air` is optional. `changes_per_hour` is how often the air inside is replaced by leaks and open gaps.

## Method

Each surface: area x U-value x temperature difference. Air: 0.33 x volume x changes per hour x temperature difference. The same sum works for a cold day; `heat_flow` tells you the direction.

## Limits

This is a steady-state estimate. It leaves out sunshine, people, machines, the ground and the heat stored in walls. On a sunny day a dark roof takes in far more than this shows. For a whole year with sun, see [Room Heat Check](https://github.com/Shoukhin777/unlimitedbd-room-heat-check). Do not size heating or cooling equipment from this alone.

## Tests

    python -m unittest -v

The tests run on Linux and Windows with Python 3.10 and 3.13.

## License

MIT

#architecture #bim #python #opensource #unlimitedbdlabs #automation
