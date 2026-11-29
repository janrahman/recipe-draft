from recipe_draft.recipe import Nutrients, Recipe


def build_markdown_output(recipe: Recipe) -> str:
    frontmatter = (
        "---",
        f"name: {recipe.metadata.title}",
        f"source: {recipe.metadata.source}",
        f"imported_on: {recipe.metadata.imported_on}",
        "status: draft",
        "---",
        "",
    )

    document = (
        f"# {recipe.metadata.title}",
        "",
        f"**Portionen:** {recipe.yields}",
        "",
        "## Zutaten",
        "",
        *(f"- {ingredient}" for ingredient in recipe.ingredients),
        "",
        "## Zubereitung",
        "",
        *(f"1. {instruction}" for instruction in recipe.instructions),
        "",
        "## Notizen",
        "",
        "<!-- Eigene Notizen -->",
        "",
    )

    nutrients = set_nutrients_section(recipe.nutrients)

    return "\n".join(frontmatter + document + nutrients)


def set_nutrients_section(nutrients: Nutrients | None) -> tuple[str, ...]:
    if nutrients is None:
        return ()
    return (
        "## Nährwerte",
        "",
        f"Energie: {nutrients.calories}",
        f"Eiweiß: {nutrients.protein}",
        f"Fett: {nutrients.fat}",
        f"Kohlenhydrate: {nutrients.carbohydrates}",
        "",
    )
