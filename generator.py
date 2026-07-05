import json
from pathlib import Path
from jinja2 import Template


def map_struct_code(field_type, size):
    if field_type == "int":
        if size <= 1:
            return "b"
        if size <= 2:
            return "h"
        if size <= 4:
            return "i"
        return "q"
    if field_type == "float":
        return "f"
    if field_type == "bool":
        return "?"
    if field_type == "string":
        return f"{size}s"
    raise ValueError(f"Unsupported type: {field_type}")


def main():
    interface_path = Path("interface.json")
    output_path = Path("generated_models.py")
    template_path = Path("templates/model_template.jinja2")

    with interface_path.open("r", encoding="utf-8") as fh:
        interface = json.load(fh)

    template_str = template_path.read_text(encoding="utf-8")

    rendered_types = []
    for type_def in interface["types"]:
        fields = []
        for field in type_def["fields"]:
            field_type = field["type"]
            size = field.get("size", 0)
            fields.append(
                {
                    "name": field["name"],
                    "type": field_type,
                    "size": size,
                    "struct_code": map_struct_code(field_type, size),
                }
            )

        format_parts = [field["struct_code"] for field in fields]
        format_string = f"<{''.join(format_parts)}"
        rendered_types.append(
            {
                "name": type_def["name"],
                "fields": fields,
                "init_signature": ", ".join(field["name"] for field in fields),
                "format_string": format_string,
                "constructor_args": ", ".join(field["name"] for field in fields),
            }
        )

    template = Template(template_str)
    rendered = template.render(types=rendered_types)
    output_path.write_text(rendered.strip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
