import json
from pathlib import Path

CONFIG_PATH = (
    Path(__file__).resolve().parent.parent / "config" / "devices.json"
)

def get_device_config(device_name: str=None):

    with open(CONFIG_PATH, "r") as file:
        config = json.load(file)

    if device_name is None:
        device_name = config["default_device"]

    devices = config["devices"]

    if device_name not in devices:
        raise ValueError(f"Device '{device_name}' not found in configuration."
                         f"Available devices: {list(devices.keys())}"
                         )

    return devices[device_name]

def get_app_config(app_version: str=None):

    apps_path = (
        Path(__file__).resolve().parent.parent / "config" / "apps.json"
    )

    with open(apps_path, "r") as file:
        config = json.load(file)

    if app_version is None:
        app_version = config["default_version"]

    apps = config["apps"]

    if app_version not in apps:
        raise ValueError(f"App version '{app_version}' not found in configuration."
                         f"Available versions: {list(apps.keys())}"
                         )

    return apps[app_version]

def get_default_app_version():

    apps_path = (
        Path(__file__).resolve().parent.parent
        / "config"
        / "apps.json"
    )

    with open(apps_path, "r") as file:
        config = json.load(file)

    return config["default_version"]

    
    