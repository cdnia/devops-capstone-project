"""Tests for application configuration."""

import importlib
import os
import unittest
from unittest.mock import patch

from service import config


class TestConfig(unittest.TestCase):
    """Application configuration tests."""

    def test_database_uri_from_environment_parts(self):
        """It should build DATABASE_URI from individual environment values."""
        with patch.dict(
            os.environ,
            {
                "DATABASE_URI": "",
                "DATABASE_USER": "postgres",
                "DATABASE_PASSWORD": "pgs3cr3t",
                "DATABASE_NAME": "testdb",
                "DATABASE_HOST": "postgres",
            },
        ):
            module = importlib.reload(config)

            self.assertEqual(
                module.DATABASE_URI,
                "postgresql://postgres:pgs3cr3t@postgres:5432/testdb",
            )

        importlib.reload(config)