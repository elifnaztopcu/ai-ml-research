"""Run offline tests against the actual upstream course_auth.py.

Azure identity and dotenv are stubbed at the dependency boundary, not the
function under test. No token, account, endpoint or cloud request is used.
"""
import importlib.util
import os
from pathlib import Path
import sys
import types
import unittest
from unittest.mock import Mock, patch


UPSTREAM = Path(__file__).resolve().parent.parent / "task1-ai-agents" / "course_auth.py"


class FakeClientAuthenticationError(Exception):
    pass


class CoursePreflightTests(unittest.TestCase):
    def setUp(self):
        self.client = Mock()
        self.credential_factory = Mock(return_value=self.client)
        modules = {name: types.ModuleType(name) for name in (
            "azure", "azure.core", "azure.core.exceptions", "azure.identity", "dotenv"
        )}
        modules["azure.core.exceptions"].ClientAuthenticationError = FakeClientAuthenticationError
        modules["azure.identity"].AzureCliCredential = self.credential_factory
        modules["dotenv"].load_dotenv = Mock(return_value=False)
        with patch.dict(sys.modules, modules):
            spec = importlib.util.spec_from_file_location("upstream_course_auth", UPSTREAM)
            self.course = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(self.course)

    def test_missing_config(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaisesRegex(ValueError, "AZURE_AI_PROJECT_ENDPOINT"):
                self.course.foundry_preflight()
        self.credential_factory.assert_not_called()

    def test_malformed_endpoint(self):
        with patch.dict(os.environ, {"AZURE_AI_PROJECT_ENDPOINT": "not-a-url", "AZURE_AI_MODEL_DEPLOYMENT_NAME": "demo"}, clear=True):
            with self.assertRaisesRegex(ValueError, "project endpoint"):
                self.course.foundry_preflight()
        self.credential_factory.assert_not_called()

    def test_valid_config_requests_expected_audience(self):
        endpoint = "https://example.services.ai.azure.com/api/projects/demo"
        with patch.dict(os.environ, {"AZURE_AI_PROJECT_ENDPOINT": endpoint, "AZURE_AI_MODEL_DEPLOYMENT_NAME": "demo-model"}, clear=True):
            observed_endpoint, model, credential = self.course.foundry_preflight()
        self.assertEqual((observed_endpoint, model), (endpoint, "demo-model"))
        self.assertIs(credential, self.client)
        self.client.get_token.assert_called_once_with("https://ai.azure.com/.default")

    def test_authentication_error_is_actionable(self):
        self.client.get_token.side_effect = FakeClientAuthenticationError("synthetic failure")
        with patch.dict(os.environ, {"AZURE_AI_PROJECT_ENDPOINT": "https://example.services.ai.azure.com/api/projects/demo", "AZURE_AI_MODEL_DEPLOYMENT_NAME": "demo-model"}, clear=True):
            with self.assertRaisesRegex(RuntimeError, "az login"):
                self.course.foundry_preflight()


if __name__ == "__main__":
    unittest.main()
