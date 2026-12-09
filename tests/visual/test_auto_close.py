"""Browser coverage for the Expander Card auto-close timer."""

from playwright.sync_api import Page, expect

from ha_testcontainer.visual.scenario_runner import (
    clear_scenario,
    goto_scenario,
    push_scenario,
)


def test_auto_close(ha, ha_page: Page, ha_url: str, ha_lovelace_url_path: str) -> None:
    scenario = {
        "id": "expander_auto_close",
        "view_path": "expander-auto-close",
        "card": {
            "type": "custom:expander-card",
            "title": "Auto-close test",
            "animation": False,
            "auto-close": 2,
            "cards": [{"type": "markdown", "content": "Auto-close content"}],
        },
    }

    try:
        push_scenario(ha, ha_lovelace_url_path, scenario)
        goto_scenario(ha_page, ha_url, ha_lovelace_url_path, scenario["view_path"])

        toggle_button = ha_page.get_by_role("button", name="Auto-close test", exact=True)
        card = ha_page.locator("expander-card").filter(has=toggle_button)
        toggle = card.get_by_role("button", name="Auto-close test", exact=True)
        expect(card.locator(".children-container.close")).to_be_attached()

        toggle.click()
        expect(card.locator(".children-container.open")).to_be_attached(timeout=1000)
        expect(card.locator(".children-container.close")).to_be_attached(timeout=5000)
    finally:
        clear_scenario(ha, ha_lovelace_url_path)
