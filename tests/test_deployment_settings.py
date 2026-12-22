import os
import unittest


class DeploymentSettingsTests(unittest.TestCase):
    def test_region_comes_from_the_deployment(self):
        # Set by the deployment environment; CI doesn't configure it yet.
        self.assertEqual(os.environ.get("SLUGIFY_REGION"), "eu-west-1")
