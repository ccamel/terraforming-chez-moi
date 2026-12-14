import unittest
from unittest.mock import patch

import io
import json

from update_dependencies import (
    latest_mosquitto_version,
    update_craft,
    update_home_assistant,
    update_mqtt,
    update_zeroclaw,
    update_zwave,
)


class UpdateDependenciesTest(unittest.TestCase):
    def setUp(self):
        self.craft = (
            'variable "designcraft_version" {\n  default = "0.22.0"\n}\n'
            'variable "designcraft_sha256" {\n  default = "old"\n}\n'
        )
        self.release = {
            "tag_name": "v0.23.0",
            "assets": [
                {"name": "designcraft-web-0.23.0.zip", "digest": "sha256:" + "a" * 64}
            ],
        }
        self.home = (
            'variable "home_assistant_image" {\n'
            '  default = "ghcr.io/home-assistant/home-assistant:2026.12.2"\n}\n'
        )

    def test_craft_updates_version_and_digest(self):
        result = update_craft(self.craft, "designcraft", self.release)
        self.assertIn('default = "0.23.0"', result)
        self.assertIn('default = "' + "a" * 64 + '"', result)

    def test_craft_rejects_missing_digest(self):
        self.release["assets"][0]["digest"] = None
        with self.assertRaises(ValueError):
            update_craft(self.craft, "designcraft", self.release)

    def test_craft_does_not_downgrade(self):
        self.release["tag_name"] = "v0.21.0"
        self.assertEqual(
            update_craft(self.craft, "designcraft", self.release), self.craft
        )

    @patch("update_dependencies.subprocess.run")
    def test_home_assistant_checks_image_before_update(self, run):
        result = update_home_assistant(self.home, {"tag_name": "2027.1.0"})
        self.assertIn("home-assistant:2027.1.0", result)
        run.assert_called_once()

    @patch("update_dependencies.subprocess.run")
    def test_home_assistant_does_not_downgrade(self, run):
        self.assertEqual(
            update_home_assistant(self.home, {"tag_name": "2026.11.9"}), self.home
        )
        run.assert_not_called()

    @patch("update_dependencies.urllib.request.urlopen")
    def test_mosquitto_selects_latest_stable_across_pages(self, urlopen):
        pages = [
            {
                "results": [
                    {"name": "2.9.9", "tag_status": "active"},
                    {"name": "3.0.0-rc1", "tag_status": "active"},
                ],
                "next": "https://hub.docker.com/next",
            },
            {
                "results": [
                    {"name": "2.10.0", "tag_status": "active"},
                    {"name": "4.0.0", "tag_status": "inactive"},
                ],
                "next": None,
            },
        ]
        urlopen.side_effect = [io.BytesIO(json.dumps(page).encode()) for page in pages]
        self.assertEqual(latest_mosquitto_version(), "2.10.0")

    def test_mqtt_updates_only_image_and_never_downgrades(self):
        content = "services:\n  mosquitto:\n    image: eclipse-mosquitto:2.0.22\n"
        self.assertEqual(
            update_mqtt(content, "2.1.4"),
            content.replace("eclipse-mosquitto:2.0.22", "eclipse-mosquitto:2.1.4"),
        )
        self.assertEqual(update_mqtt(content, "2.0.21"), content)
        with self.assertRaises(ValueError):
            update_mqtt("services: {}", "2.1.4")

    @patch("update_dependencies.subprocess.run")
    def test_zwave_checks_image_and_never_downgrades(self, run):
        content = 'variable "zwave_js_ui_image" {\n  default = "zwavejs/zwave-js-ui:11.27.3"\n}\n'
        self.assertIn(
            "zwave-js-ui:11.28.0", update_zwave(content, {"tag_name": "v11.28.0"})
        )
        run.assert_called_once()
        run.reset_mock()
        self.assertEqual(update_zwave(content, {"tag_name": "v11.27.2"}), content)
        run.assert_not_called()

    @patch("update_dependencies.subprocess.run")
    def test_zeroclaw_checks_image_and_never_downgrades(self, run):
        content = (
            'variable "zeroclaw_image" {\n'
            '  default = "ghcr.io/ccamel/zeroclaw-runtime:v0.8.5-ubuntu24.04"\n}\n'
        )
        self.assertIn(
            "zeroclaw-runtime:v0.8.6-ubuntu24.04",
            update_zeroclaw(content, {"tag_name": "v0.8.6"}),
        )
        run.assert_called_once()
        run.reset_mock()
        self.assertEqual(update_zeroclaw(content, {"tag_name": "v0.8.4"}), content)
        run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
