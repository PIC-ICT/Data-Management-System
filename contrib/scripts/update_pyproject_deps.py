#!/usr/bin/env python3
"""
Script to update pyproject.toml dependency groups from generated requirements files.
This maintains the existing requirements-generate workflow while updating the modern
pyproject.toml format instead of creating separate requirements files.
"""

import os
import sys


def read_requirements_file(filepath):
    """Read and parse a requirements file, returning a list of dependencies."""
    if not os.path.exists(filepath):
        return []

    dependencies = []
    with open(filepath, 'r') as f:
        for line in f:
            line = line.strip()
            # Skip empty lines, comments, and -r references
            if line and not line.startswith('#') and not line.startswith('-r'):
                # Handle -e prefix (editable installs)
                if line.startswith('-e '):
                    line = line[3:]  # Remove '-e ' prefix
                dependencies.append(line)

    return dependencies


def update_pyproject_toml():
    """Update pyproject.toml dependency groups from temporary requirements files."""

    # Read temporary requirements files
    temp_files = {
        'build': '/tmp/build.txt',
        'dev': '/tmp/development.txt',
        'documentation_base': '/tmp/documentation.txt',
        'documentation_override': '/tmp/documentation_override.txt',
        'testing': '/tmp/testing.txt',
        'production_base': '/tmp/base.txt',  # All production deps except Django
        'production_common': '/tmp/common.txt',  # Django only
    }

    deps = {}
    for group, filepath in temp_files.items():
        deps[group] = read_requirements_file(filepath)

    # Merge documentation dependencies
    documentation_deps = deps['documentation_base'] + deps['documentation_override']
    # Remove duplicates while preserving order
    seen = set()
    documentation_deps = [
        x for x in documentation_deps if not (x in seen or seen.add(x))
    ]

    # Merge production dependencies (base + common = main dependencies)
    production_deps = deps['production_base'] + deps['production_common']
    # Remove duplicates while preserving order
    seen = set()
    production_deps = [x for x in production_deps if not (x in seen or seen.add(x))]

    # Map to final dependency groups
    final_groups = {
        'build': sorted(deps['build']),
        'dev': sorted(deps['dev']),
        'documentation': sorted(documentation_deps),
        'testing': sorted(deps['testing']),
    }

    # Read current pyproject.toml
    pyproject_path = 'pyproject.toml'
    with open(pyproject_path, 'r') as f:
        lines = f.readlines()

    # Find and update dependency sections
    in_dependency_groups = False
    updated_lines = []
    i = 0

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # Check if we're entering main dependencies section
        if stripped == 'dependencies = [':
            updated_lines.append(line)
            # Write all production dependencies
            for dep in sorted(production_deps):
                updated_lines.append(f'  "{dep}",\n')

            # Skip lines until we find the end of dependencies
            i += 1
            depth = 1
            while i < len(lines) and depth > 0:
                next_line = lines[i].strip()
                if '[' in next_line:
                    depth += next_line.count('[')
                if ']' in next_line:
                    depth -= next_line.count(']')
                i += 1
            updated_lines.append(']\n')
            continue

        # Check if we're entering dependency-groups section
        if stripped == '[dependency-groups]':
            in_dependency_groups = True
            updated_lines.append(line)
            i += 1
            continue

        # Check if we're leaving dependency-groups section
        if (
            in_dependency_groups
            and stripped.startswith('[')
            and not stripped.startswith('[dependency-groups]')
        ):
            in_dependency_groups = False
            current_group = None
            updated_lines.append(line)
            i += 1
            continue

        if in_dependency_groups:
            # Check if this line starts a new group
            for group_name in final_groups.keys():
                if stripped.startswith(f'{group_name} = ['):
                    current_group = group_name
                    # Write the group header
                    updated_lines.append(f'{group_name} = [\n')
                    # Write all dependencies for this group
                    for dep in final_groups[group_name]:
                        updated_lines.append(f'  "{dep}",\n')
                    updated_lines.append(']\n')

                    # Skip lines until we find the end of this group
                    i += 1
                    depth = 1
                    while i < len(lines) and depth > 0:
                        next_line = lines[i].strip()
                        if '[' in next_line:
                            depth += next_line.count('[')
                        if ']' in next_line:
                            depth -= next_line.count(']')
                        i += 1
                    current_group = None
                    break
            else:
                # Not a group we're updating, keep the line
                updated_lines.append(line)
                i += 1
        else:
            # Not in dependency sections, keep the line
            updated_lines.append(line)
            i += 1

    # Write updated content back to pyproject.toml
    with open(pyproject_path, 'w') as f:
        f.writelines(updated_lines)

    print('Updated pyproject.toml:')
    print(f'  main dependencies: {len(production_deps)} dependencies')
    for group_name, group_deps in final_groups.items():
        if group_deps:
            print(f'  {group_name}: {len(group_deps)} dependencies')


if __name__ == '__main__':
    try:
        update_pyproject_toml()
        print('Successfully updated pyproject.toml dependency groups')
    except Exception as e:
        print(f'Error updating pyproject.toml: {e}', file=sys.stderr)
        sys.exit(1)
