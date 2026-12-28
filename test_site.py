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
        p.goto("http://localhost:8765/")
        p.screenshot(path=f"/tmp/test{width}.png")
        p.locator(".controls button").last.click()
        assert "471" in p.locator(".controls a").inner_text()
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
