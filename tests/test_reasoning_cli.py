import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

class CliTests(unittest.TestCase):
    def test_end_to_end(self):
        with tempfile.TemporaryDirectory() as d:
            request=Path(d)/"request.json"
            request.write_text(json.dumps({"n":3,"required":[[0,1]],"forbidden":[[0,2]],"assumptions":["connected"],"propositions":[[1,2]]}),encoding="utf-8")
            command=[sys.executable,"-m","examples.reasoning_cli",str(request),"--database",str(Path(d)/"knowledge.db")]
            first=json.loads(subprocess.check_output(command,text=True))
            second=json.loads(subprocess.check_output(command,text=True))
            self.assertEqual(first["claims"][0]["status"],"necessary")
            self.assertTrue(second["base"]["reused"])
