import os
import shutil
import subprocess

import httpx
from dotenv import load_dotenv

def merge_env(existing_env: str, updates: dict[str, str]) -> str:
    env_dict: dict[str, str] = {}
    for line in existing_env.splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            k, v = line.split("=", 1)
            env_dict[k] = v

    merged_dict = env_dict | updates
    return "".join(f"{k}={v}\n" for k, v in merged_dict.items())


def main():
    load_dotenv()

    app_id = os.environ["APP_ID"]
    rg = os.environ["AZ_RESOURCE_GROUP"]
    sa = os.environ["AZ_STORAGE_ACCOUNT"]

    az_exe = shutil.which("az")
    if not az_exe:
        raise RuntimeError("Azure CLI ('az') was not found on PATH")

    res = subprocess.run(
        [
            az_exe, "storage", "account", "show-connection-string",
            "--name", sa,
            "--resource-group", rg,
            "--output", "tsv",
        ],
        text=True,
        capture_output=True,
        check=True,
    )

    conn_str = res.stdout.strip()
    if not conn_str:
        raise RuntimeError(f"The Storage Account Connection String was empty")

    if os.environ.get("GITHUB_ACTIONS") == "true":
        print(f"::add-mask::{conn_str}")


    with httpx.Client(
            headers={"x-api-key": os.environ["DOKPLOY_API_KEY"]},
            base_url=os.environ["DOKPLOY_BASE_URL"].rstrip("/"),
            timeout=30.0,
    ) as client:
        resp = client.get("/application.one", params={"applicationId": app_id})
        resp.raise_for_status()


        app_data = resp.json()
        app_host = app_data.get("domains")[0].get("host")
        app_env = app_data.get("env")

        if not isinstance(app_host, str) or not app_host.strip():
            raise RuntimeError("Empty hostname returned from Dokploy; aborting updates")

        if not isinstance(app_env, str) or not app_env.strip():
            raise RuntimeError("Empty env returned from Dokploy; aborting update")

        merged_env = merge_env(app_env, {
            "AZ_STORAGE_CONNECTION_STRING": conn_str,
            "NEXT_PUBLIC_SITE_URL": f"https://{app_host}",
        })

        client.post(
            "/application.update",
            json={"applicationId": app_id, "env": merged_env},
        ).raise_for_status()


        client.post(
            "/application.deploy",
            json={"applicationId": app_id},
        ).raise_for_status()



if __name__ == "__main__":
    main()