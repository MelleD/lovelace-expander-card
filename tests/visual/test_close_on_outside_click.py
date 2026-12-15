"""Browser coverage for the Expander Card close-on-outside-click option."""

from collections.abc import Iterator
from contextlib import contextmanager

import pytest
from playwright.sync_api import Locator, Page, expect

from ha_testcontainer.visual.scenario_runner import (
    clear_scenario,
    goto_scenario,
    push_scenario,
)


@contextmanager
def _outside_click_card(
    ha, page: Page, ha_url: str, dashboard_path: str, *, includes_title: bool = False
) -> Iterator[Locator]:
    scenario = {
        "id": "expander_close_on_outside_click",
        "view_path": "expander-close-on-outside-click",
        "card": {
            "type": "custom:expander-card",
            "animation": False,
            "close-on-outside-click": True,
            "outside-click-includes-title": includes_title,
            "title-card": {"type": "markdown", "content": "Outside-click title"},
            "cards": [{"type": "markdown", "content": "Outside-click content"}],
        },
    }

    try:
        push_scenario(ha, dashboard_path, scenario)
        goto_scenario(page, ha_url, dashboard_path, scenario["view_path"])

        card = page.locator("expander-card").filter(has_text="Outside-click title")
        toggle = card.get_by_role("button", name="Toggle button", exact=True)
        expect(card.locator(".children-container.close")).to_be_attached()
        toggle.click()
        expect(card.locator(".children-container.open")).to_be_attached(timeout=1000)
        yield card
    finally:
        clear_scenario(ha, dashboard_path)


def _click_outside(page: Page, card: Locator) -> None:
    """Click a point in the viewport below the card, away from it."""
    box = card.bounding_box()
    viewport = page.viewport_size
    assert box is not None
    assert viewport is not None
    x = box["x"] + box["width"] / 2
    y = min(box["y"] + box["height"] + 100, viewport["height"] - 5)
    page.mouse.click(x, y)


def test_outside_click_closes(
    ha, ha_page: Page, ha_url: str, ha_lovelace_url_path: str
) -> None:
    with _outside_click_card(ha, ha_page, ha_url, ha_lovelace_url_path) as card:
        _click_outside(ha_page, card)
        expect(card.locator(".children-container.close")).to_be_attached(timeout=1000)


def test_click_on_content_keeps_open(
    ha, ha_page: Page, ha_url: str, ha_lovelace_url_path: str
) -> None:
    with _outside_click_card(ha, ha_page, ha_url, ha_lovelace_url_path) as card:
        card.get_by_text("Outside-click content").click()
        ha_page.wait_for_timeout(300)
        expect(card.locator(".children-container.open")).to_be_attached(timeout=100)


def test_click_on_title_keeps_open_by_default(
    ha, ha_page: Page, ha_url: str, ha_lovelace_url_path: str
) -> None:
    with _outside_click_card(ha, ha_page, ha_url, ha_lovelace_url_path) as card:
        card.get_by_text("Outside-click title").click()
        ha_page.wait_for_timeout(300)
        expect(card.locator(".children-container.open")).to_be_attached(timeout=100)


def test_click_on_title_closes_when_included(
    ha, ha_page: Page, ha_url: str, ha_lovelace_url_path: str
) -> None:
    with _outside_click_card(
        ha, ha_page, ha_url, ha_lovelace_url_path, includes_title=True
    ) as card:
        card.get_by_text("Outside-click title").click()
        expect(card.locator(".children-container.close")).to_be_attached(timeout=1000)


@contextmanager
def _external_toggle_card(
    ha, page: Page, ha_url: str, dashboard_path: str, *, animation: bool
) -> Iterator[tuple[Locator, Locator]]:
    scenario = {
        "id": "expander_outside_click_external_toggle",
        "view_path": "expander-outside-click-external-toggle",
        "card": {
            "type": "vertical-stack",
            "cards": [
                {
                    "type": "button",
                    "name": "External toggle",
                    "icon": "mdi:arrow-expand-vertical",
                    "tap_action": {
                        "action": "fire-dom-event",
                        "expander-card": {
                            "data": {
                                "expander-card-id": "outside-click-external",
                                "action": "toggle",
                            }
                        },
                    },
                },
                {
                    "type": "custom:expander-card",
                    "title": "External target",
                    "expander-card-id": "outside-click-external",
                    "animation": animation,
                    "close-on-outside-click": True,
                    "cards": [
                        {"type": "markdown", "content": "External target content"}
                    ],
                },
            ],
        },
    }

    try:
        push_scenario(ha, dashboard_path, scenario)
        goto_scenario(page, ha_url, dashboard_path, scenario["view_path"])

        toggle = page.get_by_role("button", name="External target", exact=True)
        card = page.locator("expander-card").filter(has=toggle)
        external = page.get_by_text("External toggle", exact=True)
        expect(card.locator(".children-container.close")).to_be_attached()
        yield card, external
    finally:
        clear_scenario(ha, dashboard_path)


@pytest.mark.parametrize("animation", [False, True])
def test_external_toggle_takes_precedence(
    ha, ha_page: Page, ha_url: str, ha_lovelace_url_path: str, animation: bool
) -> None:
    with _external_toggle_card(
        ha, ha_page, ha_url, ha_lovelace_url_path, animation=animation
    ) as (card, external):
        # closed -> open -> closed through the external button
        external.click()
        expect(card.locator(".children-container.open")).to_be_attached(timeout=2000)
        external.click()
        expect(card.locator(".children-container.close")).to_be_attached(timeout=2000)

        # an unrelated outside tap still closes the expander
        external.click()
        expect(card.locator(".children-container.open")).to_be_attached(timeout=2000)
        _click_outside(ha_page, card)
        expect(card.locator(".children-container.close")).to_be_attached(timeout=2000)
