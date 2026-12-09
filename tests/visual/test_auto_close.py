"""Browser coverage for the Expander Card auto-close timer."""

from collections.abc import Iterator
from contextlib import contextmanager

from playwright.sync_api import Locator, Page, expect

from ha_testcontainer.visual.scenario_runner import (
    clear_scenario,
    goto_scenario,
    push_scenario,
)


@contextmanager
def _auto_close_card(
    ha, page: Page, ha_url: str, dashboard_path: str, *, pause_on_hover: bool = False
) -> Iterator[Locator]:
    scenario = {
        "id": "expander_auto_close",
        "view_path": "expander-auto-close",
        "card": {
            "type": "custom:expander-card",
            "title": "Auto-close test",
            "animation": False,
            "auto-close": 2,
            "auto-close-pause-on-hover": pause_on_hover,
            "cards": [{"type": "markdown", "content": "Auto-close content"}],
        },
    }

    try:
        push_scenario(ha, dashboard_path, scenario)
        goto_scenario(page, ha_url, dashboard_path, scenario["view_path"])

        toggle = page.get_by_role("button", name="Auto-close test", exact=True)
        card = page.locator("expander-card").filter(has=toggle)
        expect(card.locator(".children-container.close")).to_be_attached()
        toggle.click()
        expect(card.locator(".children-container.open")).to_be_attached(timeout=1000)
        yield card
    finally:
        clear_scenario(ha, dashboard_path)


def test_auto_close(ha, ha_page: Page, ha_url: str, ha_lovelace_url_path: str) -> None:
    with _auto_close_card(ha, ha_page, ha_url, ha_lovelace_url_path) as card:
        expect(card.locator(".children-container.close")).to_be_attached(timeout=5000)


def test_auto_close_pauses_on_hover(
    ha, ha_page: Page, ha_url: str, ha_lovelace_url_path: str
) -> None:
    with _auto_close_card(
        ha, ha_page, ha_url, ha_lovelace_url_path, pause_on_hover=True
    ) as card:
        # The opening click leaves the pointer on the card. Wait past the configured
        # delay to verify it stays open without any further pointer activity.
        ha_page.wait_for_timeout(2200)
        expect(card.locator(".children-container.open")).to_be_attached(timeout=100)

        ha_page.mouse.move(0, 0)
        expect(card.locator(".children-container.close")).to_be_attached(timeout=5000)
