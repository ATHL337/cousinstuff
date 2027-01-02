import json
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

rows = json.loads(Path("public/recipes/index.json").read_text())
with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page(service_workers="block")
    page.goto("http://127.0.0.1:8765/")
    search = page.locator("#searchInput")
    count = page.locator("#recipeCount")
    cards = page.locator("#recipeList .recipe-tile")
    expect(count).to_contain_text(f"{len(rows)} recipes available")
    expect(cards).to_have_count(0)
    search.fill("picca")
    expect(cards).to_have_count(1)
    expect(cards.first).to_contain_text("Vault Sunburst Shrimp Piccata")
    expect(cards.locator("img")).to_have_count(0)
    search.fill("zzzz-no-such-recipe")
    expect(count).to_contain_text("0 of")
    search.fill("")
    expect(cards).to_have_count(0)
    search.fill("chicken")
    expect(cards.filter(has_text="Marry Me Chicken").locator("img")).to_have_count(1)
    expect(cards.filter(has_text="Overseer\'s Chicken & Dumplings").locator("img")).to_have_count(1)
    page.goto("http://127.0.0.1:8765/recipes/")
    expect(cards).to_have_count(len(rows))
    page.locator("#categoryFilter").select_option(label="Main Dishes")
    expect(cards).to_have_count(sum(r["category"] == "Main Dishes" for r in rows))
    page.locator("#clearRecipeFilters").click()
    expect(cards).to_have_count(len(rows))
    for slug, photos in [("vault-sunburst-shrimp-piccata", 0), ("marry-me-chicken-pre-war-love-story", 1)]:
        page.goto("http://127.0.0.1:8765/recipes/" + slug + "/")
        expect(page.locator(".recipe-hero img.recipe-photo")).to_have_count(photos)
    # Authentic New Year's Day photography; no family votes inferred.
    for slug in ["blue-ridge-caravan-bbq-ribs", "lucky-dwellers-new-years-peas"]:
        page.goto("http://127.0.0.1:8765/recipes/" + slug + "/")
        hero = page.locator(".recipe-hero img.recipe-photo")
        expect(hero).to_have_count(1)
        expect(hero).to_have_attribute("src", "/img/recipes/" + slug + ".webp")
        assert hero.evaluate("img => img.complete && img.naturalWidth > 0") or hero.evaluate("img => img.decode().then(() => img.naturalWidth > 0)")
        pairing = page.locator('#recipe-body img[src="/img/recipes/new-years-day-caravan-feast.webp"]')
        expect(pairing).to_have_count(1)
        assert pairing.evaluate("img => img.decode().then(() => img.naturalWidth > 0)")
        row = next(r for r in rows if r["permalink"].rstrip("/").endswith("/" + slug))
        assert row["image"] == "/img/recipes/" + slug + ".webp"
        assert row["rads"]["model"] == "unscored"
    # Multi-method recipe: select before ingredients; water and instructions agree.
    recipe_url = "http://127.0.0.1:8765/recipes/pelaez-family-arroz-con-salchichas/"
    page.set_viewport_size({"width": 390, "height": 844})
    page.goto(recipe_url)
    assert page.locator("[data-method-choice]").evaluate("el => Boolean(el.compareDocumentPosition(document.querySelector('#recipe-body h2')) & Node.DOCUMENT_POSITION_FOLLOWING)")
    picker = page.locator("[data-method-choice]")
    expect(picker).to_be_visible()
    expect(page.locator(".recipe-hero img.recipe-photo")).to_have_count(1)
    arroz = next(r for r in rows if r["permalink"].rstrip("/").endswith("/pelaez-family-arroz-con-salchichas"))
    assert arroz["rads"]["model"] == "approval" and arroz["rads"]["scoreDisplay"] == "100"
    assert arroz["rads"]["approved"] == arroz["rads"]["evaluated"] == arroz["rads"]["household"] == 6
    assert arroz["rads"]["notification"] == "Everyone liked that"
    primary = picker.locator("input[value=primary]")
    alternate = picker.locator("input[value=alternate]")
    water = page.locator("[data-method-ingredient]")
    water_check = page.get_by_role("checkbox", name="Prepared 3 1/2 cups water", exact=True)
    expect(primary).to_be_checked()
    expect(water).to_have_text("3 1/2 cups water")
    expect(page.locator("[data-cooking-method=primary]")).to_be_visible()
    expect(page.locator("[data-cooking-method=alternate]")).to_be_hidden()
    expect(page.locator(".recipe-ingredient-label input")).to_have_count(17)
    expect(page.get_by_role("checkbox", name="Prepared 1 tsp ground turmeric (for golden color)", exact=True)).to_be_visible()
    water_check.check()
    # Native keyboard change, not a custom click handler.
    primary.focus()
    primary.press("ArrowDown")
    expect(alternate).to_be_checked()
    expect(water).to_have_text("3 cups water")
    expect(page.get_by_role("checkbox", name="Prepared 3 cups water", exact=True)).not_to_be_checked()
    expect(page.locator("[data-cooking-method=primary]")).to_be_hidden()
    expect(page.locator("[data-cooking-method=alternate] > ol > li")).to_have_count(7)
    expect(page.locator("[data-cooking-method=alternate]")).to_be_visible()
    page.context.grant_permissions(["clipboard-read", "clipboard-write"])
    page.get_by_role("button", name="Copy shopping list").click()
    expect(page.get_by_role("button", name="Copied!")).to_be_visible()
    clipboard = page.evaluate("navigator.clipboard.readText()")
    assert "3 cups water" in clipboard and "3 1/2 cups water" not in clipboard
    page.emulate_media(media="print")
    expect(picker).to_be_hidden()
    expect(page.locator("[data-cooking-method=alternate]")).to_be_visible()
    expect(page.locator("[data-cooking-method=primary]")).to_be_hidden()
    page.emulate_media(media="screen")
    primary.check()
    expect(water).to_have_text("3 1/2 cups water")
    expect(page.locator("[data-cooking-method=primary]")).to_be_visible()
    page.goto("http://127.0.0.1:8765/recipes/pelaez-family-frijoles-negros/")
    expect(page.locator("[data-method-choice]")).to_have_count(0)
    expect(page.locator(".recipe-ingredient-label input")).to_have_count(13)
    fallback = browser.new_page(java_script_enabled=False, service_workers="block")
    fallback.goto(recipe_url)
    expect(fallback.locator("[data-method-choice]")).to_be_hidden()
    expect(fallback.locator("[data-method-ingredient]")).to_contain_text("3 1/2 cups water (stovetop) or 3 cups water (NuWave Duet)")
    expect(fallback.locator("[data-cooking-method=primary]")).to_be_visible()
    expect(fallback.locator("[data-cooking-method=alternate]")).to_be_visible()
    expect(fallback.locator("[data-recipe-share]")).to_be_hidden()
    # Ingredient-group variation: shared checkmarks, correct quantities, numbered
    # steps, copy and print stay synchronized for all three dumpling choices.
    dumpling_url = "http://127.0.0.1:8765/recipes/chicken-and-dumplings/"
    page.goto(dumpling_url)
    expect(page.locator(".recipe-hero img.recipe-photo")).to_have_count(1)
    expect(page.locator(".recipe-hero img.recipe-photo")).to_have_attribute("src", "/img/recipes/chicken-and-dumplings.webp")
    dumplings = next(r for r in rows if r["permalink"].rstrip("/").endswith("/chicken-and-dumplings"))
    assert dumplings["rads"]["model"] == "approval" and dumplings["rads"]["scoreDisplay"] == "100"
    assert dumplings["rads"]["approved"] == dumplings["rads"]["evaluated"] == dumplings["rads"]["household"] == 6
    assert dumplings["rads"]["notification"] == "Everyone liked that"
    variation = page.locator("[data-variation-choice]")
    expect(variation).to_be_visible()
    assert variation.evaluate("el => Boolean(el.compareDocumentPosition(document.querySelector('#recipe-body h2')) & Node.DOCUMENT_POSITION_FOLLOWING)")
    shared = page.get_by_role("checkbox", name="Prepared 1 cup whole milk (stew)", exact=True)
    shared.check()
    page.get_by_role("checkbox", name="Prepared 2 cups all-purpose flour (homemade dumplings)", exact=True).check()
    for option, count, included, excluded in [
        ("bisquick", 17, "2 cups Bisquick Original", "2 cups all-purpose flour"),
        ("biscuits", 16, "1 can (about 16 oz)", "2 cups Bisquick Original"),
        ("primary", 21, "2 cups all-purpose flour", "2 cups Bisquick Original"),
    ]:
        variation.locator(f"input[value={option}]").check()
        expect(shared).to_be_checked()
        expect(page.locator(".recipe-kitchen-progress")).to_have_text(f"1 / {count} ingredients checked")
        expect(page.locator(".recipe-ingredient-label:visible")).to_have_count(count)
        expect(page.locator(f"[data-variation-instructions={option}] > ol > li")).to_have_count(7)
        expect(page.locator("[data-variation-instructions]:visible")).to_have_count(1)
        expect(page.locator(f"[data-variation-instructions={option}]")).to_be_visible()
        page.get_by_role("button", name="Copy shopping list").click()
        expect(page.get_by_role("button", name="Copied!")).to_be_visible()
        clipboard = page.evaluate("navigator.clipboard.readText()")
        assert included in clipboard and excluded not in clipboard and "1 cup whole milk (stew)" in clipboard
        page.emulate_media(media="print")
        expect(variation).to_be_hidden()
        expect(page.locator("[data-variation-instructions]:visible")).to_have_count(1)
        expect(page.locator(".recipe-ingredient-label:visible")).to_have_count(count)
        page.emulate_media(media="screen")
    variation.locator("input[value=bisquick]").check()
    expect(page.locator("[data-variation-instructions=bisquick] > ol > li").nth(5)).to_contain_text("uncovered for 10 minutes")
    fallback.goto(dumpling_url)
    expect(fallback.locator("[data-variation-choice]")).to_be_hidden()
    expect(fallback.locator("[data-variation-label]:visible")).to_have_count(9)
    expect(fallback.locator("[data-variation-instructions]:visible")).to_have_count(3)
    # Shared action bar: all recipes (including legacy) use the same canonical URL
    # and keep Cook visually primary, with touch targets and wrapping at narrow widths.
    for slug in ["pelaez-family-arroz-con-salchichas", "vault-sunburst-shrimp-piccata", "marry-me-chicken-pre-war-love-story"]:
        page.goto("http://127.0.0.1:8765/recipes/" + slug + "/")
        bar = page.locator(".recipe-actions")
        expect(bar.locator(":scope > a, :scope > button")).to_have_text(["Cook", "Share", "Print", "Back"])
        expect(bar.locator("a.accent")).to_have_text("Cook")
        expect(bar.get_by_role("button", name="Share", exact=True)).to_be_visible()
        assert page.locator("#recipe-share-url").input_value() == page.locator('link[rel="canonical"]').get_attribute("href")
        for width in [320, 390, 1024]:
            page.set_viewport_size({"width": width, "height": 844})
            for theme in ["light", "dark"]:
                for skin in ["corp", "pip"]:
                    page.evaluate("""([theme, skin]) => {
                        const root = document.documentElement;
                        if (theme === 'dark') root.dataset.theme = 'dark'; else delete root.dataset.theme;
                        root.dataset.skin = skin;
                    }""", [theme, skin])
                    assert bar.evaluate("""el => [...el.querySelectorAll(':scope > a, :scope > button')].every(button => {
                        const r = button.getBoundingClientRect();
                        return r.height >= 44 && r.left >= 0 && r.right <= innerWidth + 1;
                    })""")
        page.emulate_media(media="print")
        expect(bar).to_be_hidden()
        page.emulate_media(media="screen")

    # Exercise real clipboard on the local secure context (browser permission granted above).
    page.evaluate("Object.defineProperty(navigator, 'share', {configurable: true, value: undefined})")
    page.get_by_role("button", name="Share", exact=True).click()
    expect(page.locator("[data-share-status]")).to_have_text("Recipe link copied.")
    assert page.evaluate("navigator.clipboard.readText()") == page.locator('link[rel="canonical"]').get_attribute("href")

    # No Web Share API: copy the canonical URL, not the current fragment/query.
    # Chromium headless cannot open a real OS share sheet, so use deterministic
    # Web Share and clipboard stubs for API success, cancellation and failure.
    share_page = browser.new_page(service_workers="block")
    share_page.add_init_script("""(() => {
        Object.defineProperty(navigator, 'share', { configurable: true, value: undefined });
        Object.defineProperty(navigator, 'clipboard', { configurable: true, value: {
            writeText: async value => { window.copiedLink = value; }
        } });
    })()""")
    share_page.goto(recipe_url + "?campaign=test#recipe-body")
    canonical = share_page.locator('link[rel="canonical"]').get_attribute("href")
    share_button = share_page.get_by_role("button", name="Share", exact=True)
    share_button.focus()
    share_button.press("Enter")
    expect(share_page.locator("[data-share-status]")).to_have_text("Recipe link copied.")
    assert share_page.evaluate("window.copiedLink") == canonical
    share_page.evaluate("""() => {
        window.copiedLink = null;
        Object.defineProperty(navigator, 'canShare', {configurable: true, value: () => true});
        Object.defineProperty(navigator, 'share', {configurable: true, value: async data => { window.sharedData = data; }});
    }""")
    share_button.click()
    assert share_page.evaluate("window.sharedData.url") == canonical
    assert "Golden Rations" in share_page.evaluate("window.sharedData.title")
    assert share_page.evaluate("window.copiedLink") is None
    share_page.evaluate("""() => {
        Object.defineProperty(navigator, 'share', {configurable: true, value: async () => { throw new DOMException('Cancelled', 'AbortError'); }});
    }""")
    share_button.click()
    expect(share_page.locator("[data-share-status]")).to_have_text("")
    assert share_page.evaluate("window.copiedLink") is None
    share_page.evaluate("""() => {
        Object.defineProperty(navigator, 'share', {configurable: true, value: async () => { throw new DOMException('Not allowed', 'NotAllowedError'); }});
    }""")
    share_button.click()
    expect(share_page.locator("[data-share-status]")).to_have_text("Recipe link copied.")
    assert share_page.evaluate("window.copiedLink") == canonical
    share_page.evaluate("""() => {
        Object.defineProperty(navigator, 'clipboard', {configurable: true, value: { writeText: async () => { throw new Error('Denied'); } }});
    }""")
    share_button.click()
    expect(share_page.locator("[data-share-status]")).to_have_text("Copy this link to share the recipe.")
    expect(share_page.locator("#recipe-share-url")).to_be_visible()
    expect(share_page.locator("#recipe-share-url")).to_be_focused()
    assert share_page.locator("#recipe-share-url").input_value() == canonical
    share_page.emulate_media(media="print")
    expect(share_page.locator(".recipe-actions")).to_be_hidden()
    print("Recipe sharing: responsive action bar, all four theme/skin combinations, canonical URL, keyboard, native-share success/cancel/error, clipboard/manual fallback, print and no-JS PASS")
    browser.close()
