"""Render an isolated resume-builder project using its own template when present."""

import argparse
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Prepared application copy")
    parser.add_argument("--builder", type=Path, required=True, help="resume-builder skill directory")
    args = parser.parse_args()
    scripts = args.builder.resolve() / "scripts"
    if not (scripts / "render.py").is_file():
        parser.error(f"Missing resume-builder renderer in {scripts}")
    sys.path.insert(0, str(scripts))
    import render
    import resume_model

    project = args.project.resolve()
    data = resume_model.load_resume(str(project / "resume.json"))
    templates = project / "work" / "templates"
    local_template = templates / data["meta"]["template_id"]
    result = render.render_project(
        str(project), templates_dir=str(templates) if local_template.is_dir() else None
    )
    print(Path(result["build_dir"]) / "resume.pdf")


if __name__ == "__main__":
    main()
