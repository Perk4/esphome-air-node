#!/usr/bin/env python3

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

IDS = (
    "sen66_temp",
    "sen66_humidity",
    "sen66_voc",
    "sen66_nox",
    "sen66_co2",
    "sen66_pm10",
    "sen66_pm25",
    "sen66_pm40",
    "sen66_pm100",
)

PRINTED_IDS = (
    "sen66_pm25",
    "sen66_co2",
    "sen66_voc",
    "sen66_nox",
    "sen66_temp",
    "sen66_humidity",
)

ENTITY_IDS = (
    "sensor.air_node_temperature",
    "sensor.air_node_humidity",
    "sensor.air_node_voc_index",
    "sensor.air_node_nox_index",
    "sensor.air_node_co2",
    "sensor.air_node_pm1",
    "sensor.air_node_pm2_5",
    "sensor.air_node_pm4",
    "sensor.air_node_pm10",
)


def load(rel: str) -> str:
    path = ROOT / rel
    assert path.is_file(), f"missing {rel}"
    return path.read_text(encoding="utf-8")


def main() -> None:
    air = load("esphome/air-node.yaml")
    sen66 = load("esphome/packages/sen66.yaml")
    mock = load("esphome/packages/sen66-mock.yaml")
    eink = load("esphome/packages/eink.yaml")
    lovelace = load("homeassistant/lovelace.yaml")

    assert "packages/sen66.yaml" in air, "air-node.yaml must include packages/sen66.yaml"
    assert "packages/eink.yaml" in air, "air-node.yaml must include packages/eink.yaml"

    for sensor_id in IDS:
        needle = f"id: {sensor_id}"
        assert needle in sen66, f"sen66.yaml must define {needle}"
        assert needle in mock, f"sen66-mock.yaml must define {needle}"

    assert "platform: sen6x" in sen66, "sen66.yaml must set platform: sen6x"
    assert "type: SEN66" in sen66, "sen66.yaml must set type: SEN66"
    assert "i2c" not in mock, "sen66-mock.yaml must not use i2c"

    assert "waveshare_epaper" in eink, "eink.yaml must use waveshare_epaper"
    assert "model: 2.13inv3" in eink, "eink.yaml must set model: 2.13inv3"
    for sensor_id in PRINTED_IDS:
        needle = f"id({sensor_id})"
        assert needle in eink, f"eink.yaml must reference {needle}"

    for entity_id in ENTITY_IDS:
        assert entity_id in lovelace, f"lovelace.yaml must contain {entity_id}"

    esphome_cmd = None
    which = shutil.which("esphome")
    if which is not None:
        esphome_cmd = [which]
    else:
        probe = subprocess.run(
            [sys.executable, "-m", "esphome", "version"],
            capture_output=True,
            text=True,
        )
        if probe.returncode == 0:
            esphome_cmd = [sys.executable, "-m", "esphome"]

    if esphome_cmd is None:
        print("esphome not installed. skipped esphome config.")
    else:
        print(f"running {' '.join(esphome_cmd)} config esphome/air-node.yaml")
        proc = subprocess.run(
            esphome_cmd + ["config", "esphome/air-node.yaml"],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        sys.stdout.write(proc.stdout)
        sys.stderr.write(proc.stderr)
        assert proc.returncode == 0, f"esphome config exited {proc.returncode}"

    print("checked without a board:")
    print("- files exist")
    print("- air-node.yaml includes sen66 and eink packages")
    print("- sen66.yaml and sen66-mock.yaml define all nine ids")
    print("- sen66.yaml uses platform sen6x and type SEN66")
    print("- eink.yaml uses waveshare_epaper model 2.13inv3 and the printed ids")
    print("- lovelace.yaml contains the nine entity_ids")
    print("- esphome config (only if esphome is installed)")
    print("still needs a board:")
    print("- USB flash")
    print("- I2C 0x6B")
    print("- e-ink pixels")
    print("- HA discovery")
    print("- real SEN66 after warm-up")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
