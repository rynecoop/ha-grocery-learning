"""Exercise real HA setup and authenticated dashboard in a disposable config."""
import asyncio
import logging
from pathlib import Path
import shutil
import socket
import tempfile

import aiohttp
from homeassistant import loader
from homeassistant.auth.const import GROUP_ID_ADMIN
from homeassistant.components.frontend import DATA_PANELS
from homeassistant.config_entries import ConfigEntryState
from homeassistant.bootstrap import async_from_config_dict
from homeassistant.core import HomeAssistant

ROOT = Path(__file__).resolve().parents[1]

async def run():
    with tempfile.TemporaryDirectory(prefix="lla-ha-") as directory:
        shutil.copytree(ROOT / "custom_components/grocery_learning",
                        Path(directory) / "custom_components/grocery_learning")
        with socket.socket() as listener:
            listener.bind(("127.0.0.1", 0))
            port = listener.getsockname()[1]
        hass = HomeAssistant(directory)
        loader.async_setup(hass)
        try:
            configured = await async_from_config_dict({
                "homeassistant": {"latitude": 0, "longitude": 0, "elevation": 0,
                                  "time_zone": "UTC", "unit_system": "metric"},
                "http": {"server_host": "127.0.0.1", "server_port": port},
                "frontend": {}, "local_todo": {}, "input_text": {},
                "input_boolean": {}, "input_number": {}, "input_select": {},
                "grocery_learning": {},
            }, hass)
            assert configured is not None, "Home Assistant bootstrap failed"
            required = {"http", "websocket_api", "frontend", "panel_custom", "grocery_learning"}
            missing = required.difference(hass.config.components)
            assert not missing, f"Home Assistant did not load required integrations: {sorted(missing)}"
            await hass.async_start()
            flow = await hass.config_entries.flow.async_init("grocery_learning", context={"source": "user"})
            assert flow["type"] == "form", flow
            result = await hass.config_entries.flow.async_configure(flow["flow_id"], {"dashboard_name": "Local List Assist", "categories": "produce,dairy"})
            assert result["type"] == "create_entry", result
            await hass.async_block_till_done()
            entries = hass.config_entries.async_entries("grocery_learning")
            assert len(entries) == 1 and entries[0].state is ConfigEntryState.LOADED, entries
            assert hass.data["grocery_learning"]["runtime_ready"]
            assert "grocery-app" in hass.data.get(DATA_PANELS, {}), "Sidebar panel not registered"
            assert hass.services.has_service("grocery_learning", "add_to_list")
            user = await hass.auth.async_create_user("Lab admin", group_ids=[GROUP_ID_ADMIN])
            refresh = await hass.auth.async_create_refresh_token(user, client_id="http://localhost/lla-lab")
            token = hass.auth.async_create_access_token(refresh)
            url = f"http://127.0.0.1:{port}/api/grocery_learning/dashboard"
            async with aiohttp.ClientSession() as session:
                async with session.get(url) as response:
                    assert response.status == 401
                async with session.get(url, headers={"Authorization": f"Bearer {token}"}) as response:
                    assert response.status == 200
                    payload = await response.json()
                    assert not payload.get("error"), payload
                    assert "lists" in payload and "settings" in payload
            print("PASS: real HA config flow, service registration and authenticated dashboard")
        finally:
            await hass.async_stop(force=True)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(run())
