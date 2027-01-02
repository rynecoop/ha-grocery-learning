"""Regression checks for the opt-in auto-update blueprint (PyYAML and Jinja2)."""
import pathlib
import re
import unittest

import jinja2
import yaml

BLUEPRINT_PATH = "blueprints/automation/local_list_assist_auto_update.yaml"
REPO = "https://github.com/rynecoop/ha-grocery-learning"
DEFAULT_TIME = "03:00:00"


class BlueprintLoader(yaml.SafeLoader):
    """Read Home Assistant's !input references without resolving them."""


BlueprintLoader.add_constructor("!input", lambda loader, node: loader.construct_scalar(node))


class AutoUpdateTests(unittest.TestCase):
    def setUp(self):
        self.blueprint = yaml.load(
            (pathlib.Path(__file__).resolve().parents[1] / BLUEPRINT_PATH).read_text(),
            Loader=BlueprintLoader,
        )
        self.actions = self.blueprint["actions"]
        self.entity = "update.example"
        self.status = "on"
        self.candidate = "v1.2.3"
        self.attributes = {
            "latest_version": self.candidate,
            "installed_version": "v1.2.2",
            "in_progress": False,
            "release_url": REPO + "/releases/tag/" + self.candidate,
        }
        self.env = jinja2.Environment(undefined=jinja2.StrictUndefined)
        self.env.tests["match"] = lambda value, pattern: re.match(pattern, value) is not None
        self.env.globals.update(
            is_state=lambda entity, state: entity == self.entity and self.status == state,
            state_attr=lambda entity, name: self.attributes.get(name) if entity == self.entity else None,
        )

    def guard(self, index):
        return self.env.from_string(self.actions[index]["value_template"]).render(
            selected_update=self.entity, candidate=self.candidate
        ) == "True"

    def test_both_release_url_formats(self):
        for path in ("/releases/tag/", "/releases/"):
            for candidate in ("v1.2.3", "1.2.3"):
                with self.subTest(path=path, candidate=candidate):
                    self.candidate = candidate
                    self.attributes["latest_version"] = candidate
                    self.attributes["release_url"] = REPO + path + candidate
                    self.assertTrue(self.guard(1))
                    self.assertTrue(self.guard(3))

    def test_beta_rc_commit_and_unknown_candidate(self):
        for candidate in ("v1.2.3-beta.1", "1.2.3b0", "v1.2.3-rc.1", "abcdef123", "main", "", None):
            with self.subTest(candidate=candidate):
                self.candidate = candidate
                self.attributes["latest_version"] = candidate
                self.attributes["release_url"] = REPO + "/releases/tag/" + str(candidate)
                self.assertFalse(self.guard(1))

    def test_wrong_repository_or_missing_url(self):
        for url in (
            "https://github.com/rynecoop/another/releases/tag/v1.2.3",
            REPO + "-other/releases/tag/v1.2.3",
            None,
        ):
            with self.subTest(url=url):
                self.attributes["release_url"] = url
                self.assertFalse(self.guard(1))
                self.assertFalse(self.guard(3))

    def test_unavailable_or_no_update(self):
        for state in ("off", "unknown", "unavailable"):
            with self.subTest(state=state):
                self.status = state
                self.assertFalse(self.guard(1))
                self.assertFalse(self.guard(3))

    def test_in_progress_and_already_installed(self):
        self.attributes["in_progress"] = True
        self.assertFalse(self.guard(1))
        self.assertFalse(self.guard(3))
        self.attributes["in_progress"] = False
        self.attributes["installed_version"] = self.candidate
        self.assertFalse(self.guard(1))
        self.assertFalse(self.guard(3))

    def test_new_candidate_during_backup_is_not_installed(self):
        self.assertTrue(self.guard(1))
        self.attributes["latest_version"] = "v1.2.4"
        self.attributes["release_url"] = REPO + "/releases/tag/v1.2.4"
        self.assertFalse(self.guard(3))

    def test_install_and_restart_safety(self):
        inputs = self.blueprint["blueprint"]["input"]
        self.assertIs(inputs["backup_first"]["default"], True)
        self.assertIs(inputs["restart_after_update"]["default"], False)
        self.assertEqual(inputs["update_time"]["default"], DEFAULT_TIME)
        self.assertEqual(self.blueprint["mode"], "single")
        self.assertEqual(self.actions[2]["then"][0]["action"], "backup.create_automatic")
        self.assertEqual(self.actions[4]["action"], "update.install")
        self.assertEqual(self.actions[4]["target"]["entity_id"], "update_entity")
        self.assertEqual(self.actions[4]["data"]["version"], "{{ candidate }}")
        self.assertIs(self.actions[5]["continue_on_timeout"], False)
        self.assertNotIn("continue_on_error", self.actions[4])
        self.assertEqual(self.actions[7]["then"][0]["action"], "homeassistant.restart")
        self.assertEqual(self.actions[7]["if"][0]["value_template"], "{{ restart_enabled }}")
        wait = self.env.from_string(self.actions[5]["wait_template"])
        self.assertEqual(wait.render(selected_update=self.entity, candidate=self.candidate), "False")
        self.attributes["installed_version"] = self.candidate
        self.assertEqual(wait.render(selected_update=self.entity, candidate=self.candidate), "True")


if __name__ == "__main__":
    unittest.main()
