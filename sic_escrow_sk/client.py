"""Thin wrapper that spawns sic-escrow-mcp and calls tools over stdio."""
import json, subprocess, os

class SicMcpClient:
    def __init__(self, rpc_url, escrow, usdc, private_key=None):
        env = {**os.environ, "SIC_RPC_URL": rpc_url, "SIC_ESCROW_ADDRESS": escrow,
               "SIC_USDC_ADDRESS": usdc}
        if private_key:
            env["SIC_PRIVATE_KEY"] = private_key
        self.proc = subprocess.Popen(
            ["npx", "-y", "sic-escrow-mcp"],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            env=env, text=True,
        )
        self._id = 0
        self._send({"jsonrpc": "2.0", "id": 0, "method": "initialize",
                    "params": {"protocolVersion": "2024-11-05", "capabilities": {},
                               "clientInfo": {"name": "sic-escrow-sk", "version": "0.1.0"}}})
        self._read()

    def _send(self, msg):
        self.proc.stdin.write(json.dumps(msg) + "\n")
        self.proc.stdin.flush()

    def _read(self):
        line = self.proc.stdout.readline()
        return json.loads(line) if line else None

    def call(self, tool, args=None):
        self._id += 1
        self._send({"jsonrpc": "2.0", "id": self._id, "method": "tools/call",
                    "params": {"name": tool, "arguments": args or {}}})
        return self._read()

    def close(self):
        self.proc.terminate()
