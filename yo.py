def extract_versions(filename: str) -> dict[str, list[str]]:
    """Extract a version-to-features adjacency map from a changelog file."""
    versions: dict[str, list[str]] = {}
    current_version: str | None = None

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if line.startswith("*"):
                if current_version is not None:
                    feature = line[1:].strip()
                    if feature:
                        versions[current_version].append(feature)
                continue

            parts = line.split()
            if len(parts) == 1:
                version_parts = parts[0].split(".")
                if len(version_parts) == 3 and all(
                    part.isdigit() for part in version_parts
                ):
                    current_version = parts[0]
                    versions.setdefault(current_version, [])
                elif line and all(character == "-" for character in line):
                    continue

    return versions


def merge_changelogs(
    first_filename: str, second_filename: str, output_filename: str
) -> None:
    """Merge two changelogs into a descending-version output changelog."""
    first_versions = extract_versions(first_filename)
    second_versions = extract_versions(second_filename)
    merged_versions = dict(first_versions)

    for version, features in second_versions.items():
        merged_versions.setdefault(version, []).extend(features)

    sorted_versions = sorted(
        merged_versions,
        key=lambda version: tuple(int(part) for part in version.split(".")),
        reverse=True,
    )

    with open(output_filename, "w") as file:
        for index, version in enumerate(sorted_versions):
            if index:
                file.write("\n")
            file.write(f"{version} --------\n")
            for feature in merged_versions[version]:
                file.write(f"* {feature}\n")











def yo(filename: str) -> bool:
    try:
        with open(filename, "r") as file:
            for line in file:
                if "yo" in line:
                    return True
    except FileNotFoundError:
        print(f"File '{filename}' not found.")
        return False
    except Exception as e:
        print(f"An error occurred: {e}")
        return False
    return False