from utils.app_version import get_installed_app_version

from utils.config_reader import (
    get_device_config,
    get_app_config,
    get_default_app_version
)


def test_app_version(driver, request):

    device_name = request.config.getoption("--device")
    app_version = request.config.getoption("--app-version")

    device = get_device_config(device_name)
    app = get_app_config(app_version)

    expected_version = app_version or get_default_app_version()

    actual_version = get_installed_app_version(
        device["udid"],
        app["bundle_id"]
    )

    print("Expected version:", expected_version)
    print("Actual version:", actual_version)

    assert actual_version == expected_version