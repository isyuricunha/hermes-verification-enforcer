"""Offline regression checks for the installed Hermes plugin contract."""
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch
import tempfile
import os

spec = importlib.util.spec_from_file_location("compat_plugin", Path(__file__).with_name("__init__.py"))
plugin = importlib.util.module_from_spec(spec)
spec.loader.exec_module(plugin)

class CompatibilityTests(unittest.TestCase):
    def test_non_coding_turn_is_not_extended(self):
        self.assertIsNone(plugin._pre_verify(coding=False, attempt=0, changed_paths=[]))

class ProfileTests(unittest.TestCase):
    def hooks(self, **values):
        from types import SimpleNamespace
        result = {}
        plugin.register(SimpleNamespace(get_config=values.get, register_hook=result.__setitem__))
        return result

    def test_custom_message_respects_native_stop_budget(self):
        verify = self.hooks(reminders=dict(general="Review. ", visual="See {files}. ", closing="Files: "))["pre_verify"]
        self.assertIsNone(verify(coding=True, attempt=1, changed_paths=["file.css"]))
        self.assertEqual(verify(coding=True, changed_paths=["file.css"])["message"],
                         "Review. See file.css. Files: file.css")
        self.assertEqual(verify(coding=True, changed_paths=["a.py"])["message"], "Review. Files: a.py")
        fallback = self.hooks(reminders={"general": "only"})["pre_verify"]
        self.assertEqual(fallback(True, 0, ["a.py"]), plugin._pre_verify(True, 0, ["a.py"]))
