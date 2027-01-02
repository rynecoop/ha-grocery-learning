"""Exercise the imported blueprint with real Home Assistant and simulated services.

Uses a disposable HA config, not a running household. Never installs code,
creates a real backup, or restarts the host.
"""
import asyncio
import logging
from pathlib import Path
import shutil
import tempfile

from homeassistant import loader
from homeassistant.bootstrap import async_from_config_dict
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError

ROOT = Path(__file__).resolve().parents[1]
BLUEPRINT_PATH = "blueprints/automation/local_list_assist_auto_update.yaml"
REPO = "https://github.com/rynecoop/ha-grocery-learning"
ENTITY = "update.test_repository"
STABLE = "v1.2.3"
OLD = "v1.2.2"


async def run():
    with tempfile.TemporaryDirectory(prefix="auto-update-lab-") as directory:
        dest = Path(directory) / "blueprints/automation/lab/auto_update.yaml"
        dest.parent.mkdir(parents=True)
        shutil.copyfile(ROOT / BLUEPRINT_PATH, dest)
        hass = HomeAssistant(directory)
        loader.async_setup(hass)
        try:
            def automation(name, **inputs):
                return {
                    "id": name,
                    "alias": name,
                    "use_blueprint": {
                        "path": "lab/auto_update.yaml",
                        "input": {"update_entity": ENTITY, **inputs},
                    },
                }

            configured = await async_from_config_dict({
                "homeassistant": {"latitude": 0, "longitude": 0, "elevation": 0,
                                  "time_zone": "UTC", "unit_system": "metric"},
                "automation": [
                    automation("auto_update_lab_default"),
                    automation("auto_update_lab_restart", backup_first=False,
                               restart_after_update=True, update_time="04:45:00"),
                ],
            }, hass)
            assert configured is not None, "HA bootstrap failed"
            await hass.async_start()
            calls = []
            fail_backup = False
            fail_install = False
            change_candidate = False

            def state(version=STABLE, status="on", repo=REPO, installed=OLD, busy=False):
                hass.states.async_set(ENTITY, status, {
                    "latest_version": version,
                    "installed_version": installed,
                    "in_progress": busy,
                    "release_url": repo + "/releases/tag/" + version,
                })

            async def backup(call):
                calls.append("backup")
                if fail_backup:
                    raise HomeAssistantError("simulated backup failure")
                if change_candidate:
                    state(version="v1.2.4")

            async def install(call):
                assert call.data["entity_id"] in (ENTITY, [ENTITY]), call.data
                assert call.data["version"] == STABLE, call.data
                calls.append("install")
                if fail_install:
                    raise HomeAssistantError("simulated install failure")
                state(status="off", installed=STABLE)

            async def notify(call):
                assert STABLE in call.data["message"], call.data
                calls.append("notify")

            async def restart(call):
                calls.append("restart")

            # Replace the external effects with test doubles. All blueprint
            # parsing, input substitution, templates and action execution are real HA.
            hass.services.async_register("backup", "create_automatic", backup)
            hass.services.async_register("update", "install", install)
            hass.services.async_register("persistent_notification", "create", notify)
            hass.services.async_register("homeassistant", "restart", restart)

            async def trigger(name="auto_update_lab_default"):
                entity_id = f"automation.{name}"
                s = hass.states.get(entity_id)
                assert s is not None and s.state == "on", (entity_id, s)
                try:
                    await hass.services.async_call(
                        "automation", "trigger", {"entity_id": entity_id},
                        blocking=True,
                    )
                except HomeAssistantError:
                    if not (fail_backup or fail_install):
                        raise
                await hass.async_block_till_done()

            state()
            await trigger()
            assert calls == ["backup", "install", "notify"], calls
            calls.clear()
            state()
            await trigger("auto_update_lab_restart")
            assert calls == ["install", "notify", "restart"], calls

            for candidate, status, repo, busy in [
                ("v1.2.3-beta.1", "on", REPO, False),
                (STABLE, "off", REPO, False),
                (STABLE, "unavailable", REPO, False),
                (STABLE, "on", "https://github.com/lab/wrong", False),
                (STABLE, "on", REPO, True),
            ]:
                calls.clear()
                state(version=candidate, status=status, repo=repo, busy=busy)
                await trigger()
                assert not calls, (candidate, status, repo, calls)

            calls.clear()
            state()
            fail_backup = True
            await trigger()
            assert calls == ["backup"], calls
            fail_backup = False

            calls.clear()
            state()
            change_candidate = True
            await trigger()
            assert calls == ["backup"], calls
            change_candidate = False

            calls.clear()
            state()
            fail_install = True
            await trigger("auto_update_lab_restart")
            assert calls == ["install"], calls
            print("PASS: HA blueprint import, defaults, opt-in restart, guards, failure paths")
        finally:
            await hass.async_stop(force=True)


if __name__ == "__main__":
    logging.basicConfig(level=logging.WARNING)
    asyncio.run(run())
