"""Azure CLI sign-in shared by the course's Foundry notebooks."""

import logging
import os
import re
from pathlib import Path

from azure.core.exceptions import ClientAuthenticationError
from azure.identity import AzureCliCredential
from dotenv import load_dotenv


def foundry_preflight() -> tuple[str, str, AzureCliCredential]:
    """Check the course configuration and token audience, not project permissions."""
    load_dotenv(Path(__file__).with_name(".env"))
    endpoint = os.getenv("AZURE_AI_PROJECT_ENDPOINT", "").strip()
    model = os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME", "").strip()
    required = {"AZURE_AI_PROJECT_ENDPOINT": endpoint, "AZURE_AI_MODEL_DEPLOYMENT_NAME": model}
    missing = [name for name, value in required.items() if not value]
    if missing:
        raise ValueError(f"Set {', '.join(missing)} in the course .env or kernel environment.")
    if not re.fullmatch(r"https://[A-Za-z0-9-]+\.services\.ai\.azure\.com/api/projects/[\w.-]+/?", endpoint):
        raise ValueError("Copy the project endpoint from Foundry > your project > Overview.")

    tenant = os.getenv("AZURE_TENANT_ID", "").strip()
    # Azure Identity's warning on a failed CLI login can include full account IDs.
    logger = logging.getLogger("azure.identity")
    previous_level = logger.level
    try:
        logger.setLevel(logging.ERROR)
        credential = AzureCliCredential(tenant_id=tenant) if tenant else AzureCliCredential()
        credential.get_token("https://ai.azure.com/.default")
    except ValueError:
        raise ValueError("Check AZURE_TENANT_ID against the project's Microsoft Entra tenant ID.") from None
    except ClientAuthenticationError:
        raise RuntimeError(
            "Could not get a Foundry token. In the kernel's environment, install the Azure CLI, "
            "run az login --tenant <tenant-id>, select the project's subscription, "
            "and restart the kernel. See 00-course-setup/README.md."
        ) from None
    finally:
        logger.setLevel(previous_level)

    print("Foundry token acquired. If an agent call returns 403, check Foundry User on the project.")
    return endpoint, model, credential
