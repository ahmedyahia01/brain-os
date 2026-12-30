"""End-to-end test over actual MCP stdio transport."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


class ProtocolTests(unittest.IsolatedAsyncioTestCase):
    async def test_real_stdio_read_and_propose(self):
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            vault = base / "vault"
            vault.mkdir()
            (vault / "BRAIN_OS.md").write_text("# Brain OS", encoding="utf-8")
            (vault / "01_inbox").mkdir()
            (vault / "10_knowledge").mkdir()
            (vault / "10_knowledge" / "Arabic.md").write_text("حركة الكاميرا مهمة", encoding="utf-8")
            params = StdioServerParameters(command=sys.executable,
                args=["-m", "brain_os_mcp", "--vault", str(vault),
                      "--review-dir", str(base / "reviews"), "serve"],
                cwd=str(Path(__file__).resolve().parents[1]))
            async with stdio_client(params) as (r, w), ClientSession(r, w) as session:
                await session.initialize()
                names = {tool.name for tool in (await session.list_tools()).tools}
                self.assertEqual(names, {"search_memory", "read_note", "find_possible_duplicates",
                                         "brain_status", "propose_capture"})
                result = await session.call_tool("search_memory", {"query": "حركة الكاميرا"})
                self.assertFalse(result.isError)
                self.assertEqual((result.structuredContent or json.loads(result.content[0].text))["hits"][0]["path"], "10_knowledge/Arabic.md")
                denied = await session.call_tool("read_note", {"path": "../BRAIN_OS.md"})
                self.assertTrue(denied.isError)
                queued = await session.call_tool("propose_capture", {"title": "درس جديد",
                    "body": "استخدم لوحة قصصية قبل التصوير", "source": "fictional test"})
                self.assertFalse(queued.isError)
                self.assertEqual((queued.structuredContent or json.loads(queued.content[0].text))["status"], "pending_human_review")
                self.assertEqual(list((vault / "01_inbox").iterdir()), [])

    async def test_read_only_server_no_proposal_tool(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "BRAIN_OS.md").write_text("# Brain OS", encoding="utf-8")
            params = StdioServerParameters(command=sys.executable,
                args=["-m", "brain_os_mcp", "--vault", str(root), "serve"],
                cwd=str(Path(__file__).resolve().parents[1]))
            async with stdio_client(params) as (r, w), ClientSession(r, w) as session:
                await session.initialize()
                names = {t.name for t in (await session.list_tools()).tools}
                self.assertNotIn("propose_capture", names)
                self.assertNotIn("approve", names)


if __name__ == "__main__":
    unittest.main()
