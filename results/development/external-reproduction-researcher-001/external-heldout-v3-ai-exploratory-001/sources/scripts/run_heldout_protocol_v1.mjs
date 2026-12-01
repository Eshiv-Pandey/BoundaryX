// Fresh loopback A2A/MCP execution for the selected held-out contract bank.
// This is deterministic reference-receiver qualification, not an LLM study.
import assert from 'node:assert/strict';
import { createHash, randomUUID } from 'node:crypto';
import { spawnSync } from 'node:child_process';
import { createServer } from 'node:http';
import { createRequire } from 'node:module';
import { existsSync, mkdirSync, readFileSync, readdirSync, statSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { performance } from 'node:perf_hooks';

const root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const args = process.argv.slice(2);
const arg = name => { const i = args.indexOf(name); return i < 0 ? undefined : args[i + 1]; };
const has = name => args.includes(name);
const hash = bytes => createHash('sha256').update(bytes).digest('hex');
const files = directory => readdirSync(directory, { withFileTypes: true }).flatMap(entry =>
  entry.isDirectory() ? files(path.join(directory, entry.name)) : [path.join(directory, entry.name)]);
const jsonBytes = value => Buffer.from(JSON.stringify(value));
const writeNew = (name, value) => {
  mkdirSync(path.dirname(name), { recursive: true });
  writeFileSync(name, JSON.stringify(value, null, 2) + '\n', { flag: 'wx' });
};
const output = path.resolve(arg('--output') ?? 'results/development/heldout-protocol-v3-001');
assert(output.startsWith(path.join(root, 'results', 'development') + path.sep), 'output must be under results/development');
assert(has('--ai-gold-exploratory'), 'explicit --ai-gold-exploratory is required; this bank has no human-approved gold');
assert(!existsSync(output), 'evidence output already exists');

const current = JSON.parse(readFileSync(path.join(root, 'benchmarks/heldout/CURRENT.json')));
const bankRoot = path.join(root, 'benchmarks/heldout', current.version);
const manifest = JSON.parse(readFileSync(path.join(bankRoot, 'manifest.json')));
for (const member of manifest.files) {
  const bytes = readFileSync(path.join(bankRoot, member.path));
  assert.equal(bytes.length, member.bytes, `manifest byte length mismatch: ${member.path}`);
  assert.equal(hash(bytes), member.sha256, `manifest hash mismatch: ${member.path}`);
}
const taskBytes = readFileSync(path.join(bankRoot, 'tasks.json'));
const freeze = JSON.parse(readFileSync(path.join(bankRoot, 'freeze.json')));
const bankHash = hash(taskBytes);
assert.equal(bankHash, freeze.tasks_sha256, 'freeze/task hash mismatch');
assert.equal(bankHash, current.tasks_sha256, 'CURRENT/task hash mismatch');
assert.equal(current.current_version_unexecuted, true, 'selected held-out bank is already marked executed');
const bank = JSON.parse(taskBytes);
assert.equal(bank.tasks.length, 20, 'unexpected held-out bank size');
const requestedIds = arg('--task-id') ? [arg('--task-id')] : bank.tasks.map(task => task.id);
const tasks = requestedIds.map(id => {
  const task = bank.tasks.find(item => item.id === id);
  assert(task, `task ID not in frozen selected bank: ${id}`);
  return task;
});
const routesWanted = (arg('--routes') ?? 'native,amirk_typed,mgcrea_typed,mgcrea_raw').split(',');
const allowedRoutes = ['native', 'amirk_typed', 'mgcrea_typed', 'mgcrea_raw'];
assert(routesWanted.length && new Set(routesWanted).size === routesWanted.length && routesWanted.every(x => allowedRoutes.includes(x)));

const py = arg('--python') ?? (process.platform === 'win32' ? 'python' : 'python3');
const mcpDistJs = files(path.join(root, 'external/mcp-a2a/dist'))
  .filter(name => name.endsWith('.js')).map(name => path.relative(root, name).replaceAll('\\', '/'));
const sourcePaths = ['scripts/run_heldout_protocol_v1.mjs', 'scripts/heldout_reference_receiver.py',
  'src/boundaryx/tasks/heldout_reference.py', `benchmarks/heldout/${current.version}/tasks.json`,
  `benchmarks/heldout/${current.version}/freeze.json`, 'external/a2a-to-mcp/package.json', 'external/a2a-to-mcp/package-lock.json',
  'external/a2a-to-mcp/dist/server.js', 'external/a2a-to-mcp/dist/tools.js',
  'external/mcp-a2a/package.json', 'external/mcp-a2a/pnpm-lock.yaml',
  ...mcpDistJs];
const sources = sourcePaths.map(name => {
  const bytes = readFileSync(path.join(root, name));
  return { path: name, bytes: bytes.length, sha256: hash(bytes) };
});
const allocation = {
  schema_version: 'boundaryx_heldout_protocol_allocation_v1',
  started_utc: new Date().toISOString(),
  bank_version: current.version,
  bank_sha256: bankHash,
  task_ids: tasks.map(task => task.id),
  routes: routesWanted,
  cells: tasks.flatMap(task => routesWanted.map(route => ({ task_id: task.id, route }))),
  evaluation_kind: 'AI-gold exploratory deterministic reference-receiver qualification',
  owner_review_exception: current.review_exception,
  human_approved_gold: false,
  model_calls: 0,
  notice: 'Real SDK/bridge loopback; deterministic reference receiver; no LLM. Outcomes do not establish LLM behavior or general performance.',
  sources,
  node: process.version,
  python_executable: py,
};
mkdirSync(output, { recursive: true });
writeNew(path.join(output, 'allocation.json'), allocation);
for (const source of sources) {
  const target = path.join(output, 'sources', source.path);
  mkdirSync(path.dirname(target), { recursive: true });
  writeFileSync(target, readFileSync(path.join(root, source.path)), { flag: 'wx' });
}

let currentLog = null;
const setupWire = [];
const events = [];
const copy = value => structuredClone(value);
const normalize = value => Array.isArray(value) ? value.map(normalize)
  : value !== null && typeof value === 'object'
    ? Object.fromEntries(Object.keys(value).sort().map(key => [key, normalize(value[key])])) : value;
const canonical = value => JSON.stringify(normalize(value));
const observe = (role, request, response, extra = {}) => {
  const entry = { sequence: currentLog ? currentLog.length : setupWire.length, role, utc: new Date().toISOString(),
    request: request === null ? null : { raw: request.toString('utf8'), bytes: request.length, sha256: hash(request) },
    response: response === null ? null : { raw: response.toString('utf8'), bytes: response.length, sha256: hash(response) }, ...extra };
  (currentLog ?? setupWire).push(entry);
};
const textPart = text => ({ content: { $case: 'text', value: text }, mediaType: 'text/plain', filename: '' });

const amirDir = path.join(root, 'external/a2a-to-mcp');
const mgcreaDir = path.join(root, 'external/mcp-a2a');
const sdkRequire = createRequire(path.join(amirDir, 'package.json'));
const sdk = await import(pathToFileURL(sdkRequire.resolve('@a2a-js/sdk')).href);
const serverSdk = await import(pathToFileURL(sdkRequire.resolve('@a2a-js/sdk/server')).href);
const { Role, TaskState, A2A_PROTOCOL_VERSION } = sdk;
const { AgentEvent, DefaultRequestHandler, InMemoryTaskStore, JsonRpcTransportHandler,
  defaultServerCallContextBuilder, UnauthenticatedUser } = serverSdk;

class ReceiverExecutor {
  async execute(context, bus) {
    const { taskId, contextId, userMessage } = context;
    const input = JSON.parse(userMessage.parts[0].content.value);
    assert.equal(input.operation, 'heldout_reference');
    const run = spawnSync(py, ['-B', path.join(root, 'scripts/heldout_reference_receiver.py')], {
      input: JSON.stringify(input.request), encoding: 'utf8', windowsHide: true, timeout: 10000, maxBuffer: 2 * 1024 * 1024,
      env: { ...process.env, PYTHONIOENCODING: 'utf-8' },
    });
    if (run.status !== 0) throw new Error(`held-out reference receiver failed: ${run.stderr || run.stdout}`);
    const result = JSON.parse(run.stdout);
    const task = context.task ?? { id: taskId, contextId,
      status: { state: TaskState.TASK_STATE_SUBMITTED, timestamp: new Date().toISOString() }, history: [userMessage], artifacts: [] };
    bus.publish(AgentEvent.task(task));
    bus.publish(AgentEvent.artifactUpdate({ taskId, contextId,
      artifact: { artifactId: randomUUID(), name: 'heldout-reference-result', description: '', parts: [textPart(JSON.stringify(result))], extensions: [] },
      append: false, lastChunk: true }));
    bus.publish(AgentEvent.statusUpdate({ taskId, contextId,
      status: { state: TaskState.TASK_STATE_COMPLETED, timestamp: new Date().toISOString(),
        message: { messageId: randomUUID(), taskId, contextId, role: Role.ROLE_AGENT,
          parts: [textPart('completed')], extensions: [], referenceTaskIds: [] } } }));
  }
  async cancelTask(taskId, bus) {
    bus.publish(AgentEvent.statusUpdate({ taskId, contextId: '', status: { state: TaskState.TASK_STATE_CANCELED } }));
  }
}

const card = { name: 'BoundaryX held-out deterministic reference receiver', description: allocation.notice,
  supportedInterfaces: [{ url: 'http://127.0.0.1:0/a2a', protocolBinding: 'JSONRPC', protocolVersion: A2A_PROTOCOL_VERSION, tenant: '' }],
  version: '1.0.0', capabilities: { streaming: false, pushNotifications: false }, defaultInputModes: ['text/plain'], defaultOutputModes: ['text/plain'],
  skills: [{ id: 'heldout-reference', name: 'Held-out deterministic reference', description: 'Evaluate one frozen contract input without reading proposed gold',
    tags: ['benchmark', 'reference'], examples: [], inputModes: ['text/plain'], outputModes: ['text/plain'], securityRequirements: [] }] };
const handler = new DefaultRequestHandler(card, new InMemoryTaskStore(), new ReceiverExecutor());
const transport = new JsonRpcTransportHandler(handler);
const http = createServer(async (req, res) => {
  try {
    const chunks = []; for await (const chunk of req) chunks.push(chunk);
    const requestBytes = Buffer.concat(chunks);
    let response;
    if (req.method === 'GET' && req.url === '/.well-known/agent-card.json') response = card;
    else if (req.method === 'POST' && req.url === '/a2a') {
      const context = defaultServerCallContextBuilder({ user: new UnauthenticatedUser(), headers: req.headers,
        requestedVersion: req.headers['a2a-version'] ?? A2A_PROTOCOL_VERSION });
      response = await transport.handle(JSON.parse(requestBytes), context);
      if (response?.[Symbol.asyncIterator]) throw new Error('This allocation forbids SSE streaming');
    } else { res.statusCode = 404; response = { error: 'route absent' }; }
    const raw = jsonBytes(response);
    observe('a2a_reference_service', requestBytes, raw, { method: req.method, path: req.url, status: res.statusCode });
    res.setHeader('content-type', 'application/json'); res.end(raw);
  } catch (error) {
    const raw = jsonBytes({ error: String(error.stack ?? error) });
    observe('a2a_reference_service_error', null, raw); res.statusCode = 500; res.end(raw);
  }
});
await new Promise((resolve, reject) => { http.once('error', reject); http.listen(0, '127.0.0.1', resolve); });
const nativeUrl = `http://127.0.0.1:${http.address().port}`;
card.supportedInterfaces[0].url = nativeUrl + '/a2a';
const nativeRpc = async (method, params) => {
  const packet = { jsonrpc: '2.0', id: randomUUID(), method, params };
  const request = jsonBytes(packet);
  const response = await fetch(nativeUrl + '/a2a', { method: 'POST',
    headers: { 'content-type': 'application/json', 'A2A-Version': '1.0' }, body: request, signal: AbortSignal.timeout(15000) });
  const raw = Buffer.from(await response.arrayBuffer());
  observe('a2a_reference_client', request, raw, { method, status: response.status });
  assert.equal(response.status, 200);
  const value = JSON.parse(raw); assert(!value.error, JSON.stringify(value));
  return value.result.task ?? value.result;
};
const userMessage = (payload, receipt) => ({ messageId: randomUUID(), role: 'ROLE_USER',
  parts: [{ text: JSON.stringify(payload) }], ...(receipt ? { taskId: receipt.id, contextId: receipt.contextId } : {}) });
const routes = {};
routes.native = {
  async send(payload, receipt) { return nativeRpc('SendMessage', { message: userMessage(payload, receipt) }); },
  async get(receipt) { const task = await nativeRpc('GetTask', { id: receipt.id, historyLength: 0 });
    assert.equal(task.id, receipt.id); assert.equal(task.contextId, receipt.contextId); return task; },
  receipt(task) { assert(task.id && task.contextId); return { id: task.id, contextId: task.contextId }; },
  decode(task) { return task.artifacts?.at(-1)?.parts?.[0]?.text; },
};

let amirBridge, mgClient, mgTransport;
if (routesWanted.includes('amirk_typed')) {
  const { createBridge } = await import(pathToFileURL(path.join(amirDir, 'dist/server.js')).href);
  amirBridge = await createBridge({ agents: { receiver: { cardUrl: nativeUrl + '/.well-known/agent-card.json' } } });
  const address = await amirBridge.listen(0, '127.0.0.1');
  const mcpUrl = address.url ?? `http://127.0.0.1:${address.port}/mcp`;
  const rpc = async (method, params, notification = false) => {
    const packet = { jsonrpc: '2.0', ...(notification ? {} : { id: randomUUID() }), method, params };
    const request = jsonBytes(packet);
    const response = await fetch(mcpUrl.endsWith('/mcp') ? mcpUrl : mcpUrl + '/mcp', { method: 'POST',
      headers: { 'content-type': 'application/json', accept: 'application/json, text/event-stream', 'mcp-protocol-version': '2025-11-25' },
      body: request, signal: AbortSignal.timeout(15000) });
    const raw = Buffer.from(await response.arrayBuffer()); observe('amirk_mcp_client', request, raw, { method, status: response.status });
    if (notification) return null;
    let value; try { value = JSON.parse(raw); } catch {
      const event = raw.toString('utf8').split('\n').find(line => line.startsWith('data:'));
      assert(event); value = JSON.parse(event.slice(5));
    }
    assert(!value.error, JSON.stringify(value)); return value.result;
  };
  const init = await rpc('initialize', { protocolVersion: '2025-11-25', capabilities: {}, clientInfo: { name: 'boundaryx-heldout', version: '1.0.0' } });
  assert.equal(init.protocolVersion, '2025-11-25'); await rpc('notifications/initialized', {}, true);
  const tool = async (name, arguments_) => { const result = await rpc('tools/call', { name, arguments: arguments_ }); assert(!result.isError, JSON.stringify(result)); return result; };
  routes.amirk_typed = {
    async send(payload, receipt) { return tool('a2a_send_message', { agent: 'receiver', text: JSON.stringify(payload),
      ...(receipt ? { taskHandle: receipt.task_handle, contextHandle: receipt.context_handle } : {}) }); },
    async get(receipt) { const task = await tool('a2a_get_task', { agent: 'receiver', taskHandle: receipt.task_handle, historyLength: 0 });
      assert.equal(task.structuredContent.taskHandle, receipt.task_handle); assert.equal(task.structuredContent.contextHandle, receipt.context_handle); return task; },
    receipt(task) { const meta = task.structuredContent; assert(meta?.taskHandle); return { task_handle: meta.taskHandle,
      context_handle: meta.contextHandle, id: meta.taskHandle, contextId: meta.contextHandle }; },
    decode(task) { return task.content?.filter(item => item.type === 'text').map(item => item.text).filter(text => text.startsWith('{') && text.includes('tasks_sha256')).at(-1); },
  };
}

if (routesWanted.some(route => route.startsWith('mgcrea'))) {
  const req = createRequire(path.join(mgcreaDir, 'package.json'));
  const { Client } = await import(pathToFileURL(req.resolve('@modelcontextprotocol/client')).href);
  const { StdioClientTransport } = await import(pathToFileURL(req.resolve('@modelcontextprotocol/client/stdio')).href);
  const config = { daemonUrl: nativeUrl, agentName: 'boundaryx-heldout', agentDescription: 'deterministic reference', peers: [nativeUrl],
    stateDir: path.join(output, 'mgcrea-state'), allowWrites: true, maxWaitSeconds: 10, channel: false, pollIntervalMs: 100, maxRetries: 0 };
  const configPath = path.join(output, 'mgcrea-config.json'); writeNew(configPath, config);
  mgTransport = new StdioClientTransport({ command: process.execPath, args: [path.join(mgcreaDir, 'dist/cli.js')], cwd: mgcreaDir,
    env: { ...process.env, A2A_CONFIG: configPath, A2A_STATE_DIR: config.stateDir, A2A_DAEMON_URL: nativeUrl,
      A2A_ALLOW_WRITES: '1', A2A_CHANNEL: '0', A2A_MAX_RETRIES: '0', A2A_TOKEN: '' }, stderr: 'pipe' });
  const sendMessage = mgTransport.send.bind(mgTransport);
  mgTransport.send = async (packet, ...rest) => { observe('mgcrea_client_message', jsonBytes(packet), null); return sendMessage(packet, ...rest); };
  mgClient = new Client({ name: 'boundaryx-heldout', version: '1.0.0' }, { capabilities: {} }); await mgClient.connect(mgTransport);
  const receiveMessage = mgTransport.onmessage;
  mgTransport.onmessage = (packet, ...rest) => { observe('mgcrea_server_message', null, jsonBytes(packet)); receiveMessage(packet, ...rest); };
  const tool = async (name, arguments_) => {
    const result = await mgClient.callTool({ name, arguments: arguments_ }, undefined, { timeout: 15000 });
    assert(!result.isError, JSON.stringify(result)); return result.structuredContent ?? JSON.parse(result.content[0].text);
  };
  routes.mgcrea_typed = {
    async send(payload, receipt) { return tool('a2a_send_message', { url: nativeUrl, text: JSON.stringify(payload),
      ...(receipt ? { task_id: receipt.id, context_id: receipt.contextId } : {}) }); },
    async get(receipt) { const task = await tool('a2a_get_task', { task_id: receipt.id, refresh: true, history_length: 0 });
      assert.equal(task.id, receipt.id); assert.equal(task.context_id, receipt.contextId); return task; },
    receipt(task) { assert(task.task?.id && task.task?.context_id); return { id: task.task.id, contextId: task.task.context_id }; },
    decode(task) { return task.artifacts?.at(-1)?.text; },
  };
  routes.mgcrea_raw = {
    async send(payload, receipt) { const value = await tool('a2a_request', { url: nativeUrl, method: 'SendMessage',
      params: { message: userMessage(payload, receipt) } }); assert(!value.error, JSON.stringify(value)); return value.result.task ?? value.result; },
    async get(receipt) { const value = await tool('a2a_request', { url: nativeUrl, method: 'GetTask',
      params: { id: receipt.id, historyLength: 0 } }); assert(!value.error, JSON.stringify(value));
      const task = value.result.task ?? value.result; assert.equal(task.id, receipt.id); assert.equal(task.contextId, receipt.contextId); return task; },
    receipt: routes.native.receipt, decode: routes.native.decode,
  };
}

const cells = [];
let errors = 0;
try {
  for (const task of tasks) for (const routeName of routesWanted) {
    const route = routes[routeName];
    const contextId = randomUUID();
    const request = { task_id: task.id, context_id: contextId, source: copy(task.source), constraints: copy(task.constraints) };
    const payload = { operation: 'heldout_reference', request };
    currentLog = [];
    const began = performance.now();
    const cell = { schema_version: 'boundaryx_heldout_protocol_cell_v1', task_id: task.id, route: routeName,
      source_payload: { task_id: task.id, source: copy(task.source), constraints: copy(task.constraints) },
      sent_payload: request, received_payload: null, task_definition_sha256: bankHash,
      status: 'unknown', answer: null, wire: null, errors: [] };
    try {
      const accepted = await route.send(payload);
      const receipt = route.receipt(accepted); cell.transport_receipt = receipt;
      const finalTask = await route.get(receipt); cell.final_public_task = finalTask;
      const resultText = route.decode(finalTask); assert(resultText, 'receiver output absent from final public read');
      const receiver = JSON.parse(resultText); cell.receiver_result = receiver;
      cell.received_payload = { task_id: receiver.task_id, context_id: receiver.context_id,
        source: receiver.received_source, constraints: receiver.received_constraints };
      const checks = {
        completed: receiver.status === 'completed',
        task_id: receiver.task_id === task.id,
        context_id: receiver.context_id === contextId,
        bank_version: receiver.bank_version === current.version,
        tasks_sha256: receiver.tasks_sha256 === bankHash,
        source_preserved: canonical(receiver.received_source) === canonical(task.source),
        constraints_preserved: canonical(receiver.received_constraints) === canonical(task.constraints),
        expected_answer: canonical(receiver.answer) === canonical(task.proposed_gold),
      };
      cell.checks = checks; cell.status = Object.values(checks).every(Boolean) ? 'pass' : 'fail';
      cell.answer = receiver.answer;
    } catch (error) {
      cell.status = 'execution_error'; cell.errors.push(String(error.stack ?? error)); errors++;
    }
    cell.elapsed_ms = performance.now() - began; cell.wire = currentLog; currentLog = null;
    writeNew(path.join(output, 'cells', `${task.id}--${routeName}.json`), cell); cells.push(cell);
    console.log(JSON.stringify({ task_id: task.id, route: routeName, status: cell.status }));
  }
} finally {
  currentLog = null;
  await mgClient?.close(); await mgTransport?.close(); await amirBridge?.close();
  http.closeAllConnections(); await new Promise(resolve => http.close(resolve));
  writeNew(path.join(output, 'setup-wire.json'), setupWire);
}

const summary = { schema_version: 'boundaryx_heldout_protocol_result_v1',
  status: errors || cells.some(cell => cell.status !== 'pass') ? 'complete_with_errors' : 'complete',
  bank_version: current.version, task_hash: bankHash, allocated_cells: allocation.cells.length, attempted_cells: cells.length,
  pass: cells.filter(cell => cell.status === 'pass').length, fail: cells.filter(cell => cell.status === 'fail').length,
  execution_errors: errors, model_calls: 0, human_approved_gold: false,
  deterministic_reference_cells_passed: cells.filter(cell => cell.status === 'pass').length,
  all_allocated_reference_cells_passed: cells.length === allocation.cells.length && cells.every(cell => cell.status === 'pass'),
  llm_application_qualification: 'Not Established',
  notice: 'AI-gold exploratory deterministic reference-receiver qualification; not an LLM application evaluation.',
  completed_utc: new Date().toISOString() };
writeNew(path.join(output, 'results.json'), summary);
writeNew(path.join(output, 'manifest.json'), { files: files(output).sort().map(name => ({
  path: path.relative(output, name).replaceAll('\\', '/'), bytes: statSync(name).size, sha256: hash(readFileSync(name)) })) });
console.log(JSON.stringify(summary));
if (errors || cells.some(cell => cell.status !== 'pass')) process.exitCode = 1;
