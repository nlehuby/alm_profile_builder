import os
import json
import argparse

def match_expression(preset_name, expression):
    if not expression:
        return False
    has_wildcard = expression[-1] == '*'
    if has_wildcard:
        return preset_name.startswith(expression[:-1])
    return preset_name == expression


def is_included(preset_name, includes):
    for expression in includes:
        if match_expression(preset_name, expression):
            return True
    return False


def keep_fields(preset_name, profile):
    include_list = profile['presets'].get('include', [])
    exclude_list = profile['presets'].get('exclude', [])
    return (
        is_included(preset_name, include_list) and
        not is_included(preset_name, exclude_list)
    )


def get_fields_list(preset_name, presets, key='fields'):
    preset = presets.get(preset_name, None)
    if preset is None:
        return []
    if not key in preset:
        # no fields in the presets: get from parent
        parent_name, _, _ = preset_name.rpartition('/')
        # /!\ recursion
        # should be fine since a 1000-level deep
        # hierarchy is bad idea anyway.
        return get_fields_list(parent_name, presets, key)
    fields = []
    for f in preset[key]:
        if f.startswith('{'):
            # get fields from template presets
            template_name = f.strip('{}')
            # /!\ recursion
            fields.extend(get_fields_list(template_name, presets, key))
        else:
            fields.append(f)
    return fields


def build_profile(profile, presets):
    new_presets = {}
    for name, preset in presets.items():
        if keep_fields(name, profile):
            new_presets[name] = dict(
                preset,
                fields=get_fields_list(name, presets, 'fields'),
                moreFields=get_fields_list(name, presets, 'morefields'),
            )
        else:
            new_presets[name] = dict(
                preset,
                readOnly=True,
                fields=[],
                moreFields=[],
            )
    return new_presets


def build(presets_file, profiles_file, output_dir=None):
    if output_dir is None:
        output_dir = os.getcwd()
    output_dir = os.path.abspath(output_dir)
    with open(profiles_file, 'r') as f:
        profiles = json.load(f)
    with open(presets_file, 'r') as f:
        presets = json.load(f)
    for profile in profiles:
        new_preset = build_profile(profile, presets)
        output_filename = os.path.join(output_dir, '%s.json' % profile['id'])
        with open(output_filename, 'w') as f:
            json.dump(new_preset, f, indent=2)
        print(f"Profile '{profile['name']}' written to '{output_filename}'")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("presets_file", help="Path to the presets file")
    parser.add_argument("profiles_file", help="Path to the profiles file")
    parser.add_argument("-o", "--output_dir", help="Output directory")
    args = parser.parse_args()
    build(args.presets_file, args.profiles_file, args.output_dir)


if __name__ == '__main__':
    main()

