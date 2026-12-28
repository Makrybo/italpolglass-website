from pathlib import Path
from playwright.sync_api import sync_playwright
import re

pages = list(Path("docs").glob("*.html"))
for f in pages:
    html = f.read_text()
    assert "noindex" in html
    for target in re.findall('(?:href|src)="([^"]+)"', html):
        if ":" not in target:
            assert (f.parent / target).exists(), target
with sync_playwright() as pw:
    browser = pw.chromium.launch(
        executable_path="/usr/bin/chromium", args=["--no-sandbox"]
    )
    p = browser.new_page(viewport={"width": 1440, "height": 900}, reduced_motion="no-preference")
    p.route("https://**", lambda route: route.abort())
    for index, brand in enumerate(["bovone", "rcn", "skillglass"]):
        for target in ["background", "button"]:
            p.goto("http://localhost:8765/")
            p.click(".pause")
            for _ in range(index):
                p.click(".next")
            hero = p.locator(".hero").bounding_box()
            p.mouse.move(hero["x"] + hero["width"] - 18, hero["y"] + 120)
            button = p.locator(".hero .btn")
            assert button.evaluate("(e) => getComputedStyle(e).backgroundColor") == "rgb(219, 17, 38)"
            assert button.evaluate("(e) => getComputedStyle(e).color") == "rgb(255, 255, 255)"
            button.hover()
            assert button.evaluate("(e) => getComputedStyle(e).backgroundColor") == "rgb(255, 255, 255)"
            assert button.evaluate("(e) => getComputedStyle(e).color") == "rgb(11, 28, 48)"
            if target == "button":
                button.click()
            else:
                p.mouse.click(hero["x"] + hero["width"] - 18, hero["y"] + 120)
            p.wait_for_url("**/" + brand + ".html")
    p.goto("http://localhost:8765/")
    p.wait_for_timeout(5200)
    assert p.locator(".hero .btn").get_attribute("href") == "rcn.html"
    p.locator(".pause").focus()
    p.keyboard.press("Enter")
    assert p.locator(".pause").get_attribute("aria-label") == "Wznów pokaz"
    p.wait_for_timeout(5200)
    assert p.locator(".hero .btn").get_attribute("href") == "rcn.html"
    p.locator(".previous").focus()
    p.keyboard.press("Enter")
    assert p.locator(".hero .btn").get_attribute("href") == "bovone.html"
    p.locator(".pause").focus()
    p.keyboard.press("Enter")
    assert p.locator(".pause").get_attribute("aria-label") == "Wstrzymaj pokaz"
    p.wait_for_timeout(5200)
    assert p.locator(".hero .btn").get_attribute("href") == "rcn.html"
    p.locator(".next").focus()
    p.keyboard.press("Enter")
    assert p.locator(".hero .btn").get_attribute("href") == "skillglass.html"
    p.locator(".hero .btn").focus()
    p.keyboard.press("Enter")
    p.wait_for_url("**/skillglass.html")
    p.close()
    for width in [1440, 390, 320, 820, 1200]:
        p = browser.new_page(
            viewport={"width": width, "height": 900},
            is_mobile=width < 500,
            has_touch=width < 500,
        )
        p.route("https://**", lambda route: route.abort())
        for f in pages:
            p.goto("http://localhost:8765/" + f.name)
            assert p.evaluate("document.documentElement.scrollWidth<=innerWidth"), (
                width,
                f,
            )
        p.goto("http://localhost:8765/firma.html")
        about = p.locator("main")
        for target in ["bovone.html", "rcn.html", "skillglass.html", "kontakt.html"]:
            assert about.locator(f'a[href="{target}"]').is_visible()
        for target in [
            "tel:+393355622250",
            "tel:+48608119225",
            "mailto:italpol@italpolglass.it",
            "mailto:italpolglass@italpolglass.pl",
            "https://italpolglass.pl/about-us/",
            "https://italpolglass.pl/contact-us/",
            "https://italpolglass.pl/home/",
            "https://swiat-szkla.pl/article/13264-budynki-przeszklone-generacji-40-komfortowe-inteligentne-bezpieczne",
        ]:
            assert about.locator(f'a[href="{target}"]').is_visible()
        assert about.locator('a[href="mailto:italpolglass@wp.eu"]').count() == 0
        about.locator('a[href="bovone.html"]').focus()
        p.keyboard.press("Enter")
        p.wait_for_url("**/bovone.html")
        p.goto("http://localhost:8765/")
        p.screenshot(path=f"/tmp/test{width}.png")
        for brand in ["rcn", "skillglass", "bovone"]:
            p.click(".next")
            assert p.locator(".hero .btn").get_attribute("href") == brand + ".html"
            assert brand.upper() in p.locator(".hero small").inner_text()
        p.click(".previous")
        p.locator(".hero").click(position={"x": width - 18, "y": 120})
        assert p.url.endswith("/skillglass.html")
        p.go_back()
        if width < 1180:
            p.click("#toggle")
            assert p.locator("nav").is_visible()
            p.click("#toggle")
        p.click(".search")
        p.fill("input", "DRILL")
        p.select_option("#brand", "skillglass")
        p.select_option("#tech", "Frezowanie")
        assert p.locator(".card:visible").count() == 2
        p.click("#clear")
        assert p.locator(".card:visible").count() == 25
        p.locator(".card").first.click()
        assert "ELB" in p.title()
        assert p.locator(".btn").get_attribute("href").startswith("mailto:")
        print(width, "OK", len(pages), flush=True)
        p.close()
    browser.close()
