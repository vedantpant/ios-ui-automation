import subprocess

def get_installed_app_version(udid, bundle_id):

    app_path = subprocess.check_output(
        [
            "xcrun",
            "simctl",
            "get_app_container",
            udid,
            bundle_id,
            "app"
        ],
        text=True
    ).strip()

    version = subprocess.check_output(
        [
            "/usr/libexec/PlistBuddy",
            "-c",
            "Print CFBundleShortVersionString",
            f"{app_path}/Info.plist"
        ],
        text=True
    ).strip()

    return version