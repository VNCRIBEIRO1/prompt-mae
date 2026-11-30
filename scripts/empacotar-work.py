"""Empacota as duas skills do repositório para importação no ChatGPT Work."""

import argparse
import posixpath
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
SKILLS = Path(".agents/skills")
ANALYSIS = "analisar-video-de-produto"
INTERPRETATION = "interpretar-presets-higgsfield"
PROJECT = Path("references/prompt-mae")
LINK = re.compile(r"(?<=\]\()(?P<path>[^\s)#]+)(?P<anchor>#[^\s)]*)?(?=\))")


def skill_files(name):
    skill = SKILLS / name
    resources = [
        path.relative_to(ROOT)
        for directory in ("agents", "assets", "references")
        for path in (ROOT / skill / directory).rglob("*")
        if path.is_file() and not any(
            part.startswith(".") or part == "__pycache__"
            for part in path.relative_to(ROOT / skill).parts
        )
    ]
    return [skill / "SKILL.md", *resources]


def project_files():
    return [
        Path("Prompt_Mae.md"),
        Path("docs/cruzamentos-de-presets.md"),
        Path("docs/escolhas-no-chat.md"),
        Path("docs/opcoes-do-chat.json"),
        Path("docs/orquestracao.md"),
        Path("docs/refinamento-storyboard.md"),
        Path("modelos/briefing-e-roteiro.md"),
        Path("modelos/revisao-e-entrega.md"),
    ]


def archive_paths(name):
    skill = SKILLS / name
    paths = {source: source.relative_to(skill) for source in skill_files(name)}
    if name == INTERPRETATION:
        paths.update({source: PROJECT / source for source in project_files()})
        helper = SKILLS / ANALYSIS
        paths[helper / "SKILL.md"] = PROJECT / "analise-video.md"
        source = helper / "references/captura-e-envio.md"
        paths[source] = PROJECT / "references/captura-e-envio.md"
    return paths


def rewrite_links(source, destination, content, paths):
    def replace(match):
        link = match["path"]
        if "://" in link or link.startswith(("mailto:", "/")):
            return match[0]

        target = Path(posixpath.normpath((source.parent / link).as_posix()))
        relative = posixpath.relpath(paths[target].as_posix(), destination.parent.as_posix())
        return relative + (match["anchor"] or "")

    return LINK.sub(replace, content)


def build(name, output):
    paths = archive_paths(name)
    with ZipFile(output / f"{name}-work.zip", "w") as archive:
        for source, destination in sorted(paths.items()):
            data = (ROOT / source).read_bytes()
            if source.suffix == ".md":
                data = rewrite_links(source, destination, data.decode("utf-8"), paths).encode("utf-8")
            entry = ZipInfo((Path(name) / destination).as_posix())
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data, compress_type=ZIP_DEFLATED)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Diretório dos ZIPs")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for name in (ANALYSIS, INTERPRETATION):
        build(name, args.output)


if __name__ == "__main__":
    main()
