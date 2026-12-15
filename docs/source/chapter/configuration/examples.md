# Examples

## Automatically close a card after inactivity

Set `auto-close` to the delay in seconds. The countdown starts when the card opens, including when it starts expanded. Leave the option unset or set it to `0` to disable the timer.

With `auto-close-reset-on-interaction: true`, actions such as clicking, typing, scrolling, or adjusting a control restart the countdown. Moving the pointer alone leaves it running. With the default value of `false`, interactions do not restart the timer.

Set `auto-close-pause-on-hover: true` to hold the card open while the mouse pointer is over it. The full delay starts again when the pointer leaves. This option is independent of the interaction reset.

This card stays open under the pointer and closes after 30 seconds of inactivity once the pointer is outside:

```yaml
type: custom:expander-card
title: Room controls
auto-close: 30
auto-close-reset-on-interaction: true
auto-close-pause-on-hover: true
cards:
  - type: entities
    entities:
      - light.living_room
```

Replace `light.living_room` with an entity from your Home Assistant instance. The timer only runs outside the dashboard editor preview.

## Close the card by tapping outside it

Set `close-on-outside-click: true` to close an open card when tapping anywhere outside it. The card closes when the tap is completed, like the browser's native popovers, so scrolling or dragging does not close it. Its expand button, its content and its title card count as inside. Empty areas of the card count as outside.

Taps inside dialogs and Bubble Card pop-ups opened from the card's content do not close it.

For a text title, add `outside-click-includes-title: true` so a tap on the title also closes the card. Leave it off when the title card is a button, so the button only performs its own action.

```yaml
type: custom:expander-card
title-card:
  type: markdown
  content: "## Living room"
close-on-outside-click: true
outside-click-includes-title: true
cards:
  - type: entities
    entities:
      - light.living_room
```

Replace `light.living_room` with an entity from your Home Assistant instance. Closing on outside taps is disabled in the dashboard editor preview.

## Title card

This is the title card example from the video on the main page, a room card. 

<img width="1032" height="280" alt="image" src="https://github.com/user-attachments/assets/afc16d00-1df8-490c-a57d-bdfb870bd797" />

It requires [Mushroom Cards](https://github.com/piitaya/lovelace-mushroom), [Vertical Stack-in Card](https://github.com/ofekashery/vertical-stack-in-card), and (Lovelace card-mod)(https://github.com/thomasloven/lovelace-card-mod)

```yaml
  - type: custom:expander-card
    child-margin-top: 0.6em
    padding: 0
    clear: true
    title-card-button-overlay: true
    title-card-clickable: true
    expanded: true
    title-card:
      type: custom:vertical-stack-in-card
      cards:
        # --- TOP ROW ---
        - type: horizontal-stack
          cards:
          
            - type: custom:mushroom-template-card
              primary: Living Room
              icon: mdi:sofa
              layout: vertical
              card_mod:
                style:
                  mushroom-shape-icon$: |
                    .shape {
                      background: none !important;
                      --shape-color: transparent !important;
                    }
                  .: |
                    ha-card {
                      background: none !important;
                      border: none !important;
                      box-shadow: none !important;
                      /* This moves the entire card (icon + text) up by 6px */
                      margin-top: -15px !important; 
                    }
                    mushroom-state-info {
                      margin-top: -25px !important; /* Keeps the tight text-to-icon gap */
                    }
                    mushroom-state-item {
                      gap: 0px !important;
                    }
                    :host {
                      --mush-icon-size: 70px;
                      --primary-text-color: white;
                      --primary-font-weight: 660;
                    }

            - type: custom:mushroom-light-card
              entity: light.fibaro_dimmer_2_living_room_spotlight
              name: Lights
              card_mod:
                style: |
                  ha-card {
                    background: none !important;
                    border: none !important;
                    box-shadow: none !important;
                    /* Reduced from 35px to 18px */
                    margin-top: 8px !important; 
                    /* Ensures the card doesn't cut off the text */
                    width: 100% !important;
                  }
              
        # --- BOTTOM ROW (Chips) ---
        - type: custom:mushroom-chips-card
          alignment: center
          chips:
            - type: template
              icon: mdi:thermometer
              icon_color: orange
              content: "21.71 °C"
              card_mod:
                style: |
                  ha-card {
                    box-shadow: none !important;
                    border: none !important;
                  }
            - type: template
              icon: mdi:water-percent
              icon_color: blue
              content: "44.89 %"
              card_mod:
                style: |
                  ha-card {
                    box-shadow: none !important;
                    border: none !important;
                  }
            - type: template
              icon: mdi:gauge
              icon_color: red
              content: "974.3 hPa"
              card_mod:
                style: |
                  ha-card {
                    box-shadow: none !important;
                    border: none !important;
                  }
            - type: template
              icon: mdi:flash
              icon_color: yellow
              content: "357 W"
              card_mod:
                style: |
                  ha-card {
                    box-shadow: none !important;
                    border: none !important;
                  }
```

Example title card that is clickable and has 2 nested cards, which is directly expanded

```yaml
    - type: custom:expander-card
      child-margin-top: 0.6em
      padding: 0
      clear: true
      title-card-button-overlay: true
      title-card-clickable: true
      expanded: true
      title-card:
        type: "custom:digital-clock"
        dateFormat:
          weekday: "long"
          day: "2-digit"
          month: "short"
        timeFormat:
          hour: "2-digit"
          minute: "2-digit"
      cards:
        - type: custom:simple-weather-card
          entity: weather.openweathermap
          primary_info:
            - wind_speed
            - wind_bearing
          secondary_info:
            - precipitation
            - precipitation_probability
        - type: custom:hourly-weather
          entity: weather.openweathermap
          icons: true
          show_precipitation_probability: true
          show_precipitation_amounts: true
          forecast_type: "hourly"
          num_segments: 10"
          label_spacing: "1"
          name: null
          show_wind: speed
```

## Heading Title card

Example with [heading](https://www.home-assistant.io/dashboards/heading/) title card to provide the possibility of styling your title.

```yaml
      - type: custom:expander-card
        title-card:
          type: heading
          heading: Title
          heading_style: title
          badges:
            - type: entity
              show_name: false
              show_state: true
              show_icon: true
              entity: light.bed_light
          icon: mdi:account
```

## Template Title card with Mushroom

If you need templates in your title, you can make good use of the Mushroom cards. Here's an example using the [Mushroom title card](https://github.com/piitaya/lovelace-mushroom/blob/main/docs/cards/title.md).

```yaml
      - type: custom:expander-card
        title-card:
          type: custom:mushroom-title-card
          title: |-
            {{ now().hour }}
```

## Simple Title

Example with title that is clickable and has 2 nested cards.

```yaml
      - type: custom:expander-card
        child-margin-top: 0.6em
        padding: 0
        title: "Test"
        title-card-button-overlay: true
        title-card-clickable: true
        cards:
          - type: custom:simple-weather-card
            entity: weather.openweathermap
            primary_info:
              - wind_speed
              - wind_bearing
            secondary_info:
              - precipitation
              - precipitation_probability
          - type: custom:hourly-weather
            entity: weather.openweathermap
            icons: true
            show_precipitation_probability: true
            show_precipitation_amounts: true
            forecast_type: "hourly"
            num_segments: 10"
            label_spacing: "1"
            name: null
            show_wind: speed
```

## Title with min-width-expanded

Example with title that is clickable and has 2 nested cards which are automatically expanded when the screen is more than 300px.

```yaml
      - type: custom:expander-card
        child-margin-top: 0.6em
        padding: 0
        title: "Test"
        title-card-button-overlay: true
        title-card-clickable: true
        min-width-expanded: 300
        cards:
          - type: custom:simple-weather-card
            entity: weather.openweathermap
            primary_info:
              - wind_speed
              - wind_bearing
            secondary_info:
              - precipitation
              - precipitation_probability
            name: in Gärtringen
          - type: custom:hourly-weather
            entity: weather.openweathermap
            icons: true
            show_precipitation_probability: true
            show_precipitation_amounts: true
            forecast_type: "hourly"
            num_segments: 10"
            label_spacing: "1"
            show_wind: speed
```

## Title card with action

The configuration below will open or close the expander when you tap the Mushroom Light Card. This means you cannot switch the light on or off by tapping it, but you can still adjust the brightness.

```yaml
    type: custom:expander-card
    title: Expander Card
    expander-card-id: my-light-card
    cards:
      - type: entities
        entities:
          - entity: sun.sun
    title-card:
      type: tile
      entity: light.bed_light
      vertical: false
      features_position: inline
      features:
        - type: light-brightness
      tap_action:
        action: fire-dom-event
        expander-card:
          data:
            expander-card-id: my-light-card
            action: toggle
```
