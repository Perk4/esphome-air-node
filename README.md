# ESPHome air node

This repo is four YAML pieces so you can learn the ESPHome path for a SEN66 node with optional e-ink and Home Assistant. It is not a product. Hardware flavor comes from [FeatureNAB/air-sensor](https://github.com/FeatureNAB/air-sensor) and the FEATURE. video.

## File map

- `esphome/air-node.yaml` board, wifi AP, and package includes
- `esphome/packages/sen66.yaml` real SEN66 on I2C (`sen66_temp`, `sen66_humidity`, `sen66_voc`, `sen66_nox`, `sen66_co2`, `sen66_pm10`, `sen66_pm25`, `sen66_pm40`, `sen66_pm100`)
- `esphome/packages/sen66-mock.yaml` template sensors with the same ids
- `esphome/packages/eink.yaml` 2.13" Waveshare page of the readings
- `homeassistant/lovelace.yaml` paste-ready entities and glance cards
- `scripts/validate.py` string checks, plus `esphome config` when installed

## Hardware assumed

XIAO ESP32-C6. SEN66 on I2C. Optional 2.13" e-ink. You do not need hardware to read or validate.

## ESPHome version

You need ESPHome 2026.3.0 or newer. Platform `sen6x` landed in that release.

## Verify without a board

1. Run `python3 scripts/validate.py`.
2. If you want schema validation, install with `pip install 'esphome>=2026.3.0'` and run the script again.

That proves the YAML parses and the ids match. It does not compile firmware, flash USB, scan I2C, draw e-ink, or join Home Assistant. The script calls `esphome config` via `esphome` on PATH, or `python3 -m esphome`.

## Verify on a board

1. Flash with `esphome run esphome/air-node.yaml`.
2. Confirm the I2C scan sees `0x6B`.
3. Wait about 60s and confirm logs show readings.
4. Confirm the e-ink redraws.
5. Confirm Home Assistant finds `air-node`.
6. Paste `homeassistant/lovelace.yaml` and confirm the cards populate.

## Mock package

In `esphome/air-node.yaml`, change the sen66 include from `packages/sen66.yaml` to `packages/sen66-mock.yaml`.

## Pin remap

CS, DC, RST, and BUSY in `esphome/air-node.yaml` match the Feature custom PCB. Change those substitutions for a generic HAT.

## Out of scope

Extra sensors, vendor app, cloud, HACS card, PCB, enclosure.
