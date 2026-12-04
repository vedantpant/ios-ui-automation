Multi-Device and Multi-App-Version Testing

The framework supports selecting iOS simulators and application builds using pytest command-line options.

Supported Devices

iPhone 17 Pro (iOS 26.0)
iPhone 17 (iOS 26.0)
Device configurations are stored in config/devices.json.

Supported Application Versions

AutomationPlayground 1.0 (Build 1)
AutomationPlayground 1.1 (Build 2)
Application configurations are stored in config/apps.json.

Compiled simulator applications are stored locally under apps/ and excluded from Git.

Run Tests on a Specific Device

pytest tests --device iphone_17_pro -s -v
pytest tests --device iphone_17 -s -v
Run Tests Against a Specific App Version

pytest tests --device iphone_17 --app-version 1.0 -s -v
pytest tests --device iphone_17 --app-version 1.1 -s -v
Verify Installed App Version

pytest tests/test_app_version.py --device iphone_17 --app-version 1.1 -s -v
The test verifies that the installed application's version matches the requested version.

Sequential Device and Version Matrix

for device in iphone_17_pro iphone_17; do
    for version in 1.0 1.1; do
        pytest tests/test_app_version.py tests/test_tap.py \
            --device "$device" \
            --app-version "$version" \
            -s -v || exit 1
    done
done
Configuration Files

config/devices.json: simulator name, iOS version, and UDID.
config/apps.json: application version, bundle ID, and local .app path.
Important

The saved .app builds must exist locally before running version-specific tests.

The framework currently executes device/version combinations sequentially.