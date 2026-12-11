import json
from unittest import IsolatedAsyncioTestCase
from unittest.mock import AsyncMock

from mcp_server_spira.features.create.tools.test_run import _record_automated_test_run_impl


class RecordTestRunReleaseTests(IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.client = AsyncMock()
        self.client.make_spira_api_post_request.return_value = {"TestRunId": 3}

    async def record(self, **kwargs):
        result = await _record_automated_test_run_impl(
            self.client, 1, "Example", "Not executed", "", 0, 2, 3, **kwargs
        )
        return json.loads(result)

    async def test_release_is_in_record_request(self):
        result = await self.record(release_id=123)
        self.assertEqual(result["data"]["test_run_id"], "TR:3")
        self.client.make_spira_api_post_request.assert_awaited_once()
        path, body = self.client.make_spira_api_post_request.call_args.args
        self.assertEqual(path, "projects/1/test-runs/record")
        self.assertEqual(body["ReleaseId"], 123)

    async def test_omitted_release_preserves_existing_request(self):
        await self.record()
        self.client.make_spira_api_post_request.assert_awaited_once()
        _, body = self.client.make_spira_api_post_request.call_args.args
        self.assertNotIn("ReleaseId", body)

    async def test_invalid_release_does_not_send_request(self):
        for release_id in (0, -1):
            with self.subTest(release_id=release_id):
                result = await self.record(release_id=release_id)
                self.assertEqual(result["error_code"], "INVALID_PARAMETER")
        self.client.make_spira_api_post_request.assert_not_awaited()
