import getpass
import json
from curl_cffi import requests
from datetime import datetime

API_BASE = "https://api.strem.io/api"

def call_stremio_api(endpoint: str, payload: dict) -> dict:
    url = f"{API_BASE}/{endpoint}"
    resp = requests.post(
        url,
        json=payload,
        impersonate="chrome",
        headers={
            "Origin": "https://stremio.com",
            "Referer": "https://stremio.com",
        },
    )
    if resp.status_code != 200:
        raise RuntimeError(f"HTTP {resp.status_code}: {resp.text[:300]}")
    return resp.json()

def login(email: str, password: str) -> str:
    response = call_stremio_api(
        "login",
        {"type": "Login", "email": email, "password": password, "facebook": False},
    )
    if "error" in response:
        raise RuntimeError(f"Login failed: {response['error']}")
    auth_key = response.get("result", {}).get("authKey")
    if not auth_key:
        raise RuntimeError("Login succeeded, but no authKey was returned.")
    return auth_key

def logout(auth_key: str):
    try:
        call_stremio_api("logout", {"type": "Logout", "authKey": auth_key})
    except Exception:
        pass

def get_addons(auth_key: str) -> list:
    response = call_stremio_api(
        "addonCollectionGet",
        {"type": "AddonCollectionGet", "authKey": auth_key, "update": True},
    )
    if "error" in response:
        raise RuntimeError(f"Stremio API Error: {response['error']}")
    return response.get("result", {}).get("addons", [])

def set_addons(auth_key: str, addons: list) -> dict:
    response = call_stremio_api(
        "addonCollectionSet",
        {"type": "AddonCollectionSet", "authKey": auth_key, "addons": addons},
    )
    if "error" in response:
        raise RuntimeError(f"Stremio API Error: {response['error']}")
    return response

def save_backup(addons: list) -> str:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"stremio_addons_backup_{timestamp}.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(addons, f, indent=2)
    return filename

def print_addons(addons: list):
    print("\nCurrent Addon Order:")
    for idx, addon in enumerate(addons, start=1):
        manifest = addon.get("manifest", {})
        name = manifest.get("name", "Unknown Addon")
        version = manifest.get("version", "")
        protected = " [Protected]" if addon.get("flags", {}).get("protected") else ""
        print(f"  {idx}. {name} (v{version}){protected}")
    print()

def main():
    print("=== Stremio Addon Reorder Tool ===")
    email = input("Stremio Email: ").strip()
    password = getpass.getpass("Stremio Password (hidden): ")

    if not email or not password:
        print("Email and password are required.")
        return

    print("Logging in...")
    try:
        auth_key = login(email, password)
    except RuntimeError as e:
        print(e)
        return

    try:
        print("Fetching your addons...")
        addons = get_addons(auth_key)
        if not addons:
            print("No addons found.")
            return

        backup_file = save_backup(addons)
        print(f"Automatic backup saved to: {backup_file}")

        while True:
            print_addons(addons)
            print("Commands:")
            print("  move <from_num> <to_num>  -> Move an addon (e.g. 'move 4 1')")
            print("  save                      -> Sync new order to Stremio and exit")
            print("  quit                      -> Exit without saving")

            cmd = input("\n> ").strip().lower().split()
            if not cmd:
                continue

            if cmd[0] == "move" and len(cmd) == 3:
                try:
                    src = int(cmd[1]) - 1
                    dst = int(cmd[2]) - 1
                    if 0 <= src < len(addons) and 0 <= dst < len(addons):
                        item = addons.pop(src)
                        addons.insert(dst, item)
                    else:
                        print("Invalid position numbers.")
                except ValueError:
                    print("Please enter valid numbers (e.g. 'move 3 1').")

            elif cmd[0] == "save":
                print("Syncing new order to Stremio...")
                set_addons(auth_key, addons)
                print("Done! Restart or reload Stremio to see the changes.")
                break

            elif cmd[0] in ("quit", "exit"):
                print("Exited without saving changes.")
                break

            else:
                print("Unknown command.")
    finally:
        logout(auth_key)

if __name__ == "__main__":
    main()
