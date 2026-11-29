from datetime import date

from recipe_scrapers import scrape_me

from recipe_draft.recipe import Metadata, Nutrients, Recipe


def scrape(url: str) -> Recipe:
    scraper = scrape_me(url)

    metadata = Metadata(
        title=scraper.title(),
        source=url,
        imported_on=date.today(),
    )

    nutrients = None
    if scraper.nutrients():
        nutrients = Nutrients(
            calories=scraper.nutrients().get("calories"),
            fat=scraper.nutrients().get("fatContent"),
            carbohydrates=scraper.nutrients().get("carbohydrateContent"),
            protein=scraper.nutrients().get("proteinContent"),
        )

    recipe = Recipe(
        metadata=metadata,
        canonical_url=scraper.canonical_url(),
        yields=scraper.yields().split(" ")[0],
        ingredients=scraper.ingredients(),
        instructions=scraper.instructions_list(),
        nutrients=nutrients,
    )

    return recipe
