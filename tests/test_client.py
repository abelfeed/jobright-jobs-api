from __future__ import annotations

import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import MagicMock, patch

from abelfeed_jobright import JobrightClient, __version__
from abelfeed_jobright.cli import main as cli_main
from abelfeed_jobright.client import ACTOR_ID


class TestJobrightClient(unittest.TestCase):
    def test_version_defined(self) -> None:
        self.assertTrue(__version__)

    def test_missing_token_raises(self) -> None:
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(ValueError):
                JobrightClient()

    @patch("abelfeed_jobright.client.ApifyClient")
    def test_fetch_calls_actor_with_expected_payload(self, mock_apify_cls: MagicMock) -> None:
        mock_instance = mock_apify_cls.return_value
        mock_instance.actor.return_value.call.return_value = {"defaultDatasetId": "ds-999"}
        mock_instance.dataset.return_value.iterate_items.return_value = [
            {"jobTitle": "Backend Engineer", "workModel": "Remote", "isH1B": True}
        ]

        client = JobrightClient(api_token="test-token")
        jobs = client.fetch(
            job_titles=["Backend Engineer"],
            country="US",
            days_ago=7,
            work_model="Remote",
            is_h1b_only=True,
            with_salary_only=True,
            max_results=15,
        )

        mock_apify_cls.assert_called_once_with("test-token")
        mock_instance.actor.assert_called_once_with(ACTOR_ID)
        mock_instance.actor.return_value.call.assert_called_once_with(
            run_input={
                "jobTitles": ["Backend Engineer"],
                "country": "US",
                "daysAgo": 7,
                "workModel": "Remote",
                "employmentType": "",
                "seniorityFilter": "",
                "locationFilter": "",
                "companyFilter": "",
                "isH1BOnly": True,
                "withSalaryOnly": True,
                "maxResults": 15,
            }
        )
        self.assertEqual(jobs[0]["jobTitle"], "Backend Engineer")

    @patch("abelfeed_jobright.cli.JobrightClient")
    def test_cli_outputs_valid_json(self, mock_client_cls: MagicMock) -> None:
        mock_client_cls.return_value.fetch.return_value = [{"jobTitle": "ML Engineer", "salaryDesc": "$180k-$220k"}]
        argv = ["jobright-fetch", "--titles", "ML Engineer, AI Engineer", "--work-model", "Remote", "--h1b-only"]
        buf = io.StringIO()
        with patch.object(sys, "argv", argv), redirect_stdout(buf):
            cli_main()

        mock_client_cls.return_value.fetch.assert_called_once_with(
            job_titles=["ML Engineer", "AI Engineer"],
            country="US",
            days_ago=0,
            work_model="Remote",
            employment_type="",
            seniority_filter="",
            location_filter="",
            company_filter="",
            is_h1b_only=True,
            with_salary_only=False,
            max_results=20,
        )
        parsed = json.loads(buf.getvalue())
        self.assertEqual(parsed[0]["jobTitle"], "ML Engineer")

    def test_server_json_manifest_valid(self) -> None:
        manifest = json.loads((Path(__file__).resolve().parents[1] / "server.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], "io.github.abelfeed/jobright-jobs")
        self.assertEqual(
            manifest["remotes"][0]["url"],
            "https://mcp.apify.com/?tools=abelfeed/jobright-jobs-fast-api",
        )


if __name__ == "__main__":
    unittest.main()
