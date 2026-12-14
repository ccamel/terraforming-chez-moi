#!/usr/bin/env python3
"""Update application versions not covered by Dependabot."""

import json
import os
import re
import subprocess
import urllib.request
from pathlib import Path


CRAFT_FILE = Path("craft.variables.tf")
HOME_ASSISTANT_FILE = Path("home-assistant.variables.tf")
ZEROCLAW_FILE = Path("zeroclaw.variables.tf")
ZWAVE_FILE = Path("zwave-js-ui.variables.tf")
MQTT_FILE = Path("templates/mqtt.compose.yaml.tftpl")


def latest_release(repository):
    request = urllib.request.Request(
        f"https://api.github.com/repos/{repository}/releases/latest",
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {os.environ['GH_TOKEN']}",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def version_parts(version):
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError(f"Unexpected version: {version}")
    return tuple(map(int, version.split(".")))


def update_default(content, variable, value):
    pattern = (
        rf'(variable "{re.escape(variable)}"\s*\{{[^}}]*?\bdefault\s*=\s*")[^"]*(")'
    )
    content, count = re.subn(
        pattern, lambda match: match[1] + value + match[2], content
    )
    if count != 1:
        raise ValueError(f"Expected one default for {variable}, found {count}")
    return content


def current_default(content, variable):
    pattern = rf'variable "{re.escape(variable)}"\s*\{{[^}}]*?\bdefault\s*=\s*"([^"]*)"'
    matches = re.findall(pattern, content)
    if len(matches) != 1:
        raise ValueError(f"Expected one default for {variable}, found {len(matches)}")
    return matches[0]


def update_craft(content, app, release):
    tag = release["tag_name"]
    if not tag.startswith("v"):
        raise ValueError(f"Unexpected {app} release tag: {tag}")
    version = tag[1:]
    current = current_default(content, f"{app}_version")
    if version_parts(version) <= version_parts(current):
        return content
    name = f"{app}-web-{version}.zip"
    assets = [asset for asset in release["assets"] if asset["name"] == name]
    if len(assets) != 1:
        raise ValueError(f"Expected one release asset {name}")
    digest = assets[0].get("digest") or ""
    if not re.fullmatch(r"sha256:[0-9a-f]{64}", digest):
        raise ValueError(f"Missing SHA-256 for {name}")
    content = update_default(content, f"{app}_version", version)
    return update_default(content, f"{app}_sha256", digest.removeprefix("sha256:"))


def latest_mosquitto_version():
    url = "https://hub.docker.com/v2/repositories/library/eclipse-mosquitto/tags?page_size=100"
    versions = []
    while url:
        with urllib.request.urlopen(url, timeout=30) as response:
            page = json.load(response)
        versions.extend(
            tag["name"]
            for tag in page["results"]
            if tag["tag_status"] == "active"
            and re.fullmatch(r"\d+\.\d+\.\d+", tag["name"])
        )
        url = page["next"]
    return max(versions, key=version_parts)


def update_mqtt(content, version):
    pattern = r"(?m)^(\s*image:\s*eclipse-mosquitto:)(\d+\.\d+\.\d+)(\s*)$"
    matches = list(re.finditer(pattern, content))
    if len(matches) != 1:
        raise ValueError(f"Expected one Mosquitto image, found {len(matches)}")
    match = matches[0]
    if version_parts(version) <= version_parts(match[2]):
        return content
    return content[: match.start(2)] + version + content[match.end(2) :]


def update_zwave(content, release):
    tag = release["tag_name"]
    if not tag.startswith("v"):
        raise ValueError(f"Unexpected Z-Wave JS UI release tag: {tag}")
    version = tag[1:]
    prefix = "zwavejs/zwave-js-ui:"
    image = current_default(content, "zwave_js_ui_image")
    if not image.startswith(prefix):
        raise ValueError(f"Unexpected Z-Wave JS UI image: {image}")
    if version_parts(version) <= version_parts(image.removeprefix(prefix)):
        return content
    image = prefix + version
    subprocess.run(
        ["docker", "manifest", "inspect", image], check=True, stdout=subprocess.DEVNULL
    )
    return update_default(content, "zwave_js_ui_image", image)


def update_zeroclaw(content, release):
    tag = release["tag_name"]
    if not tag.startswith("v"):
        raise ValueError(f"Unexpected ZeroClaw release tag: {tag}")
    version = tag[1:]
    prefix = "ghcr.io/ccamel/zeroclaw-runtime:"
    suffix = "-ubuntu24.04"
    image = current_default(content, "zeroclaw_image")
    current_tag = image.removeprefix(prefix).removesuffix(suffix)
    if (
        not image.startswith(prefix)
        or not image.endswith(suffix)
        or not current_tag.startswith("v")
    ):
        raise ValueError(f"Unexpected ZeroClaw image: {image}")
    if version_parts(version) <= version_parts(current_tag[1:]):
        return content
    image = prefix + tag + suffix
    subprocess.run(
        ["docker", "manifest", "inspect", image], check=True, stdout=subprocess.DEVNULL
    )
    return update_default(content, "zeroclaw_image", image)


def update_home_assistant(content, release):
    version = release["tag_name"]
    image = current_default(content, "home_assistant_image")
    prefix = "ghcr.io/home-assistant/home-assistant:"
    if not image.startswith(prefix):
        raise ValueError(f"Unexpected Home Assistant image: {image}")
    if version_parts(version) <= version_parts(image.removeprefix(prefix)):
        return content
    image = prefix + version
    subprocess.run(
        ["docker", "manifest", "inspect", image], check=True, stdout=subprocess.DEVNULL
    )
    return update_default(content, "home_assistant_image", image)


def main():
    craft = CRAFT_FILE.read_text()
    for app in ("designcraft", "vectorcraft", "pdfcraft"):
        craft = update_craft(craft, app, latest_release(f"storytold/{app}"))
    home_assistant = update_home_assistant(
        HOME_ASSISTANT_FILE.read_text(), latest_release("home-assistant/core")
    )
    zwave = update_zwave(ZWAVE_FILE.read_text(), latest_release("zwave-js/zwave-js-ui"))
    zeroclaw = update_zeroclaw(
        ZEROCLAW_FILE.read_text(), latest_release("zeroclaw-labs/zeroclaw")
    )
    mqtt = update_mqtt(MQTT_FILE.read_text(), latest_mosquitto_version())
    CRAFT_FILE.write_text(craft)
    HOME_ASSISTANT_FILE.write_text(home_assistant)
    ZWAVE_FILE.write_text(zwave)
    ZEROCLAW_FILE.write_text(zeroclaw)
    MQTT_FILE.write_text(mqtt)


if __name__ == "__main__":
    main()
