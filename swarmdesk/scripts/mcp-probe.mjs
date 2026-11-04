import { Client } from '@modelcontextprotocol/sdk/client/index.js';
import { StdioClientTransport } from '@modelcontextprotocol/sdk/client/stdio.js';

const agentId = process.argv[2];
const url = process.env.SWARMDESK_URL || 'http://127.0.0.1:4317';
if (!agentId) throw new Error('usage: node scripts/mcp-probe.mjs <agent-id>');

const transport = new StdioClientTransport({
  command: process.execPath,
  args: ['server/src/mcp-server.mjs'],
  env: { ...process.env, SWARMDESK_URL: url, SWARMDESK_AGENT_ID: agentId },
});
const client = new Client({ name: 'swarmdesk-config-probe', version: '0.0.1' });
await client.connect(transport);
const tools = await client.listTools();
const overview = await client.callTool({ name: 'swarmdesk_overview', arguments: {} });
const heartbeat = await client.callTool({ name: 'heartbeat', arguments: { agentId } });
const parsed = (result) => {
  const text = result.content?.[0]?.text || '';
  try { return JSON.parse(text); } catch { return text; }
};
console.log(JSON.stringify({
  agentId,
  tools: tools.tools.length,
  mission: parsed(overview).mission?.title,
  heartbeat: parsed(heartbeat),
}, null, 2));
await client.close();
