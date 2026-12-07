"""Run with: python -m unittest discover -s tests -p test_course_auth.py"""

import io
import logging
import os
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from azure.core.exceptions import ClientAuthenticationError

from course_auth import foundry_preflight


class FoundryPreflightTests(unittest.TestCase):
    def setUp(self):
        self.endpoint = "https://example.services.ai.azure.com/api/projects/example"
        self.enterContext(patch.dict(os.environ, {
            "AZURE_AI_PROJECT_ENDPOINT": self.endpoint,
            "AZURE_AI_MODEL_DEPLOYMENT_NAME": "example",
        }, clear=True))
        self.enterContext(patch("course_auth.load_dotenv"))
        self.cli = self.enterContext(patch("course_auth.AzureCliCredential", autospec=True))
        self.output = self.enterContext(redirect_stdout(io.StringIO()))

    def test_clients_reuse_the_credential_that_obtained_the_token(self):
        for tenant in ("", "example-tenant"):
            with self.subTest(tenant=tenant), patch.dict(os.environ, AZURE_TENANT_ID=tenant):
                self.cli.reset_mock()
                self.cli.return_value.get_token.return_value = "do-not-display-this-token"
                endpoint, model, credential = foundry_preflight()
                self.cli.assert_called_once_with(**({"tenant_id": tenant} if tenant else {}))
                credential.get_token.assert_called_once_with("https://ai.azure.com/.default")
                self.assertEqual((endpoint, model), (self.endpoint, "example"))
                self.assertIs(credential, self.cli.return_value)
                self.assertNotIn("do-not-display-this-token", self.output.getvalue())

    def test_missing_configuration_stops_before_authentication(self):
        del os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"]
        with self.assertRaisesRegex(ValueError, "Set AZURE_AI_MODEL_DEPLOYMENT_NAME"):
            foundry_preflight()
        self.cli.assert_not_called()

    def test_resource_endpoint_is_not_a_project_endpoint(self):
        os.environ["AZURE_AI_PROJECT_ENDPOINT"] = "https://example.services.ai.azure.com"
        with self.assertRaisesRegex(ValueError, "project endpoint"):
            foundry_preflight()
        self.cli.assert_not_called()

    def test_invalid_tenant_does_not_echo_its_value(self):
        self.cli.side_effect = ValueError("invalid private tenant value")
        with self.assertRaisesRegex(ValueError, "Check AZURE_TENANT_ID") as error:
            foundry_preflight()
        self.assertTrue(error.exception.__suppress_context__)
        self.assertNotIn("private tenant value", str(error.exception) + self.output.getvalue())

    def test_failed_sign_in_gives_remediation_without_cli_details(self):
        logger = logging.getLogger("azure.identity")
        previous = logger.level
        self.cli.return_value.get_token.side_effect = ClientAuthenticationError("private CLI details")
        with self.assertRaisesRegex(RuntimeError, "az login --tenant") as error:
            foundry_preflight()
        self.assertTrue(error.exception.__suppress_context__)
        self.assertNotIn("private CLI details", str(error.exception) + self.output.getvalue())
        self.assertEqual(logger.level, previous)


if __name__ == "__main__":
    unittest.main()
