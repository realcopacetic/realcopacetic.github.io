"""
Put ready-made add-on zips in one Kodi version's folder: python3 _add_zips.py piers a.zip b.zip

For add-ons whose zip holds built files that git doesn't (Copacetic 2, Copacetic 3.0),
where _repo_generator.py would zip the bare submodule. Each zip replaces that add-on's
older ones, then addons.xml and its md5 are rewritten.
"""

import hashlib
import shutil
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree

GITHUB_LIMIT = 100 * 1024 * 1024


def add_zip(source, zips):
    """
    Copy one zip, its addon.xml and its listed art into the zips folder.

    :param source: Path of the add-on zip.
    :param zips: The Kodi version's zips folder.
    :return: The add-on's id and version.
    """
    if source.stat().st_size > GITHUB_LIMIT:
        sys.exit(f"{source.name} is over GitHub's 100 MB limit")
    with zipfile.ZipFile(source) as archive:
        folder = archive.namelist()[0].split("/")[0]
        addon = ElementTree.fromstring(archive.read(f"{folder}/addon.xml"))
        if addon.get("id") != folder:
            sys.exit(f"{source.name}: its folder {folder} isn't the add-on's id")
        target = zips / folder
        shutil.rmtree(target, ignore_errors=True)
        assets = [a.text.strip() for a in addon.iterfind("extension/assets/*") if a.text]
        for name in ["addon.xml", *assets]:
            path = target / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(archive.read(f"{folder}/{name}"))
    version = addon.get("version")
    shutil.copy(source, target / f"{folder}-{version}.zip")
    return folder, version


def main(release, *sources):
    """
    Add the zips, then rewrite addons.xml from every add-on in the folder.

    :param release: Folder name, such as piers.
    :param sources: Paths of the add-on zips.
    """
    zips = Path(__file__).resolve().parent / release / "zips"
    for source in sources:
        print(release, *add_zip(Path(source), zips))
    addons = ElementTree.Element("addons")
    for path in sorted(zips.glob("*/addon.xml")):
        addons.append(ElementTree.parse(path).getroot())
    content = ElementTree.tostring(addons, encoding="utf-8", xml_declaration=True)
    (zips / "addons.xml").write_bytes(content)
    (zips / "addons.xml.md5").write_text(hashlib.md5(content).hexdigest())


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
