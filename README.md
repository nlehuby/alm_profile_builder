Accèslibre Mobilités Profiles builder
====================================

ALM Profiles builder is a tool used to create ligther Yukaidi presets
from an existing presets file.

A profile is a regular presets json file, except that for some of them
all `fields` and `moreFields` attributes are empty arrays.

An preset which is excluded in the profile will still be visible in
editors, but without any input form.


Preset file
-----------

A [Yukaidi-tagging-schema](https://gitlab.com/yukaimaps/yukaidi-tagging-schema) presets file
containing all existing presets. Usually <https://gitlab.com/yukaimaps/yukaidi-tagging-schema/-/blob/main/dist/presets.json?ref_type=heads>.


Profiles file
------------

A json file describing which profiles will be generated. This is an array of
objects with attributes:

- `id`: a unique identifier
- `name`: a readable name
- `presets`: which presets will be included or excluded. This is an object with
   attributes:
  - `include`: array of presets to keep. Use a wildcard (`*`) to include all
    children
  - `exclude`: array of presets to discard. Use a wildcard (`*`) to exclude all
    children.
- `fields`: optionaly override fields / moreFields per presets. This is an
  object with keys are presets names to override. Use a wildcard (`*`) to
  override for all children.
  - `required`: list of fields that should show up in forms. If the field
    exists for this preset it will be moved in `fields` ; else it will be
    moved in `moreFields`.

Exemples:

A profile including all presets

```json
{
  "id": "default",
  "name": "Default profile",
  "presets": {
    "include": ["*"]
  }
}
```

A profile with only `SitePathLink` and children, but without `SitePathLink/Quay`.
Only some fields are required :

```json
{
  "id": "test-profile",
  "name": "My test profile",
  "presets": {
    "include": [
      "SitePathLink",
      "SitePathLink/*"
    ],
    "exclude": [
      "SitePathLink/Quay"
    ],
  },
  "fields": {
    "SitePathLink/*": {
      "required": [
        "Width",
        "Incline",
        "Slope"
      ]
    }
  }
}
```

See [example_profiles.json](./example_profiles.json)


Usage
-----

Needs Python 3.

Help:

```
python main.py -h
```

Process the example file and generate output in current directory:

```
python main.py ../yukaidi-tagging-schema/dist/presets.json ./example_profiles.json -o .
```

This will write one presets file per profile in the current directory

