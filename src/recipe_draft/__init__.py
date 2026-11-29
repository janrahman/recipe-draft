from recipe_draft import args, scraper, template


def main() -> None:
    params = args.read_args()

    recipe_data = scraper.scrape(params.url)
    out = template.build_markdown_output(recipe_data)

    try:
        params.output.write_text(out, encoding="utf-8")
    except OSError as e:
        raise SystemExit(f"Cannot write to file: {e}")
