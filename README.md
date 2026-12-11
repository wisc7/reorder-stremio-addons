# Stremio Addon Reorder (Local Python Script)

A lightweight, local Python CLI script to **reorder your Stremio addons** safely on your own machine—without giving your Stremio password or `AuthKey` to third-party websites.

## Features
* **100% Local & Private:** Communicates directly with Stremio's API from your computer; credentials are never saved to disk and the temporary session is automatically logged out when you exit.
* **Automatic JSON Backups:** Creates a timestamped local backup (`stremio_addons_backup_YYYYMMDD_HHMMSS.json`) before making any changes.
* **Simple CLI Reordering:** Rearrange your catalogs, search providers, and stream addons using simple `move` commands, then sync directly to your Stremio account.

## Prerequisites
* **Python 3.8+** installed on your system
* [`curl_cffi`](https://pypi.org) (used to match standard browser TLS signatures when communicating with the Stremio API)

## Installation & Setup
run exe from: https://github.com/wisc7/reorder-stremio-addons/releases/tag/v1.0.0
OR build:

1. Clone or download this repository:
   ```bash
   git clone https://github.com
   cd reorder-stremio-addons
   ```
   *(Update the URL above if you chose a different repository name.)*

2. Install the required dependency:
   ```bash
   pip install curl_cffi
   ```

## Usage

1. Run the script in your terminal:
   ```bash
   python stremioreorder.py
   ```

2. Enter your **Stremio email and password** when prompted (works with standard email/password Stremio accounts).
3. The script will fetch your current addons, save a local JSON backup, and display your numbered addon list.
4. Use the interactive commands to rearrange your list:
   * `move <from_num> <to_num>` — Move an addon to a new position (e.g., `move 4 1` moves item 4 to the top).
   * `save` — Sync the new addon order to your Stremio account and exit.
   * `quit` — Exit without saving changes.
5. **Restart or reload Stremio** (`Ctrl + R` on desktop/web) to see the updated addon order.

## Notes & Disclaimer
* **Core Addons:** Be careful moving protected core addons (such as Cinemeta) if you rely on them for default home screen metadata and posters.
* **Disclaimer:** This is an independent, community-made utility and is not affiliated with Stremio Ltd. Use at your own risk.
