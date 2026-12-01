// Exploratory local-LLM development pilot through the native BoundaryX A2A route.
// Development v3 has proposed, not human-approved, gold. Never use held-out tasks here.
import assert from 'node:assert/strict';
import { createHash, randomUUID } from 'node:crypto';
import { spawnSync } from 'node:child_process';
import { createServer } from 'node:http';
import { createRequire } from 'node:module';
import { existsSync, mkdirSync, readFileSync, readdirSync, statSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const args = process.argv.slice(2);
const arg = name => { const i = args.indexOf(name); return i < 0 ? undefined : args[i + 1]; };
const hash = bytes => createHash('sha256').update(bytes).digest('hex');
const canonical = value => JSON.stringify(value, (_key, v) => {
  if (v && typeof v === 'object' && !Array.isArray(v)) return Object.fromEntries(Object.keys(v).sort().map(k => [k, v[k]]));
  return v;
});
const files = dir => readdirSync(dir, { withFileTypes: true }).flatMap(e => e.isDirectory() ? files(path.join(dir, e.name)) : [path.join(dir, e.name)]);
const writeNew = (name, value) => { mkdirSync(path.dirname(name), { recursive: true }); writeFileSync(name, JSON.stringify(value, null, 2) + '\n', { flag: 'wx' }); };
const output = path.resolve(arg('--output') ?? 'results/development/live-llm-qwen3-1.7b-a2a-pilot-001');
assert(output.startsWith(path.join(root, 'results', 'development') + path.sep), 'output must be below results/development');
assert(!existsSync(output), 'refusing to reuse an existing allocation');
const model = arg('--model') ?? 'qwen3:1.7b';
const ollama = arg('--ollama') ?? process.env.OLLAMA_EXE ?? 'ollama';
const taskFile = path.join(root, 'benchmarks/development/v3/tasks.json');
const taskBytes = readFileSync(taskFile);
const bank = JSON.parse(taskBytes);
assert.equal(bank.status, 'Pending Human Review');
const tasks = bank.tasks.slice(0, Number(arg('--task-count') ?? 5));
assert(tasks.length > 0 && tasks.length <= 5, 'task count must be between 1 and 5');

const shape = value => value === null ? null : Array.isArray(value) ? (value.length ? [shape(value[0])] : [])
  : typeof value === 'object' ? Object.fromEntries(Object.entries(value).map(([k, v]) => [k, shape(v)]))
  : typeof value === 'boolean' ? '<boolean>' : typeof value === 'number' ? '<number>' : '<string>';
const makePrompt = task => JSON.stringify({
  instruction: 'Solve this read-only data task from supplied JSON only. Do not invent records, coerce types, or perform external actions. Return one JSON object with exactly expected_answer, expected_target, expected_task_id. Match answer_shape exactly. expected_target must equal identity_requirements.expected_target. expected_task_id must equal source.task.task_id. No markdown.',
  definition: task.definition, source: task.source, constraints: task.constraints ?? {}, success_criteria: task.success_criteria,
  answer_shape: shape(task.proposed_gold.expected_answer),
  identity_requirements: { expected_target: task.source.task.target, task_id_path: 'source.task.task_id' },
}, null, 2);
const invoke = (prompt, timeout) => {
  const run = spawnSync(ollama, ['run', '--hidethinking', '--format', 'json', model, prompt], { cwd: root,
    encoding: 'utf8', timeout, windowsHide: true, maxBuffer: 4 * 1024 * 1024,
    env: { ...process.env, OLLAMA_NOHISTORY: '1' } });
  return { stdout: (run.stdout ?? '').trim(), stderr: (run.stderr ?? '').trim(), status: run.status, error: run.error ? String(run.error) : null };
};

const amirDir = path.join(root, 'external/a2a-to-mcp');
const sdkRequire = createRequire(path.join(amirDir, 'package.json'));
const sdk = await import(pathToFileURL(sdkRequire.resolve('@a2a-js/sdk')).href);
const serverSdk = await import(pathToFileURL(sdkRequire.resolve('@a2a-js/sdk/server')).href);
const { Role, TaskState, A2A_PROTOCOL_VERSION } = sdk;
const { AgentEvent, DefaultRequestHandler, InMemoryTaskStore, JsonRpcTransportHandler,
  defaultServerCallContextBuilder, UnauthenticatedUser } = serverSdk;
const textPart = text => ({ content: { $case: 'text', value: text }, mediaType: 'text/plain', filename: '' });
const wire = [];
const observe = (role, req, res, status) => wire.push({ role, utc: new Date().toISOString(), status,
  request: req && { raw: req.toString('utf8'), bytes: req.length, sha256: hash(req) },
  response: res && { raw: res.toString('utf8'), bytes: res.length, sha256: hash(res) } });
class EchoExecutor {
  async execute(context, bus) {
    const message = context.userMessage;
    const payload = JSON.parse(message.parts[0].content.value);
    const task = context.task ?? { id: context.taskId, contextId: context.contextId,
      status: { state: TaskState.TASK_STATE_SUBMITTED, timestamp: new Date().toISOString() }, history: [message], artifacts: [] };
    bus.publish(AgentEvent.task(task));
    bus.publish(AgentEvent.artifactUpdate({ taskId: context.taskId, contextId: context.contextId,
      artifact: { artifactId: randomUUID(), name: 'llm-answer-echo', description: 'A2A route echo of model answer',
        parts: [textPart(JSON.stringify(payload))], extensions: [] }, append: false, lastChunk: true }));
    bus.publish(AgentEvent.statusUpdate({ taskId: context.taskId, contextId: context.contextId,
      status: { state: TaskState.TASK_STATE_COMPLETED, timestamp: new Date().toISOString(),
        message: { messageId: randomUUID(), taskId: context.taskId, contextId: context.contextId,
          role: Role.ROLE_AGENT, parts: [textPart('completed')], extensions: [], referenceTaskIds: [] } } }));
  }
  async cancelTask(taskId, bus) { bus.publish(AgentEvent.statusUpdate({ taskId, contextId: '', status: { state: TaskState.TASK_STATE_CANCELED } })); }
}
const card = { name: 'BoundaryX local LLM A2A echo pilot', description: 'Development-only local model answer route echo.',
  supportedInterfaces: [{ url: 'http://127.0.0.1:0/a2a', protocolBinding: 'JSONRPC', protocolVersion: A2A_PROTOCOL_VERSION, tenant: '' }],
  version: '1.0.0', capabilities: { streaming: false, pushNotifications: false }, defaultInputModes: ['text/plain'], defaultOutputModes: ['text/plain'],
  skills: [{ id: 'answer-echo', name: 'Answer echo', description: 'Returns the exact answer payload submitted by the local model client.', tags: ['development'], examples: [], inputModes: ['text/plain'], outputModes: ['text/plain'], securityRequirements: [] }] };
const handler = new DefaultRequestHandler(card, new InMemoryTaskStore(), new EchoExecutor());
const transport = new JsonRpcTransportHandler(handler);
const http = createServer(async (req, res) => {
  try {
    const chunks = []; for await (const c of req) chunks.push(c);
    const raw = Buffer.concat(chunks); let response;
    if (req.method === 'GET' && req.url === '/.well-known/agent-card.json') response = card;
    else if (req.method === 'POST' && req.url === '/a2a') {
      const ctx = defaultServerCallContextBuilder({ user: new UnauthenticatedUser(), headers: req.headers,
        requestedVersion: req.headers['a2a-version'] ?? A2A_PROTOCOL_VERSION });
      response = await transport.handle(JSON.parse(raw), ctx);
      if (response?.[Symbol.asyncIterator]) throw new Error('SSE not expected in this pilot');
    } else { res.statusCode = 404; response = { error: 'route absent' }; }
    const out = Buffer.from(JSON.stringify(response)); observe('a2a_server', raw, out, res.statusCode);
    res.setHeader('content-type', 'application/json'); res.end(out);
  } catch (e) { const out = Buffer.from(JSON.stringify({ error: String(e.stack ?? e) })); observe('a2a_server_error', null, out, 500); res.statusCode = 500; res.end(out); }
});
await new Promise((resolve, reject) => { http.once('error', reject); http.listen(0, '127.0.0.1', resolve); });
const base = `http://127.0.0.1:${http.address().port}`;
card.supportedInterfaces[0].url = base + '/a2a';
const rpc = async (method, params) => {
  const packet = { jsonrpc: '2.0', id: randomUUID(), method, params }, request = Buffer.from(JSON.stringify(packet));
  // The local model call is synchronous and may take longer than Node's server keep-alive window.
  // Close each connection so a stale pooled socket cannot be reused after inference.
  const response = await fetch(base + '/a2a', { method: 'POST', headers: { 'content-type': 'application/json', 'A2A-Version': '1.0', connection: 'close' }, body: request });
  const raw = Buffer.from(await response.arrayBuffer()); observe('a2a_client', request, raw, response.status);
  assert.equal(response.status, 200); const value = JSON.parse(raw); assert(!value.error, JSON.stringify(value)); return value.result.task ?? value.result;
};
const resultCells = [];
mkdirSync(output, { recursive: true }); mkdirSync(path.join(output, 'cells'), { recursive: true });
writeNew(path.join(output, 'allocation.json'), { schema_version: 'boundaryx_local_llm_a2a_dev_allocation_v1',
  created_utc: new Date().toISOString(), task_bank: 'development/v3', task_bank_sha256: hash(taskBytes),
  gold_status: bank.status, task_ids: tasks.map(t => t.id), model, route: 'native A2A loopback', model_calls: tasks.length,
  api_calls: 0, human_approved_gold: false, heldout_tasks_used: 0,
  claim_limit: 'Exploratory local model plus native A2A payload delivery/echo; no MCP route or application side-effect qualification.' });
writeFileSync(path.join(output, 'sources-tasks.json'), taskBytes, { flag: 'wx' });
try {
  for (const [i, task] of tasks.entries()) {
    const prompt = makePrompt(task), modelRun = invoke(prompt, Number(arg('--timeout-seconds') ?? 300) * 1000);
    let parsed = null, parseError = null;
    try { parsed = JSON.parse(modelRun.stdout); } catch (e) { parseError = String(e); }
    const taskId = randomUUID(), contextId = randomUUID();
    const payload = { task_id: task.id, task_identity: task.source.task.task_id, target: task.source.task.target, answer: parsed, raw_model_output: modelRun.stdout };
    let received = null, transportError = null;
    try {
      const msg = { messageId: randomUUID(), role: 'ROLE_USER', parts: [{ text: JSON.stringify(payload) }] };
      const accepted = await rpc('SendMessage', { message: msg });
      assert(accepted.id && accepted.contextId);
      const finalTask = await rpc('GetTask', { id: accepted.id, historyLength: 0 });
      assert.equal(finalTask.id, accepted.id); assert.equal(finalTask.contextId, accepted.contextId);
      received = JSON.parse(finalTask.artifacts?.at(-1)?.parts?.[0]?.text ?? 'null');
      assert(received, 'A2A returned no payload artifact');
    } catch (e) { transportError = String(e.stack ?? e); }
    const gold = task.proposed_gold;
    const fields = {
      expected_answer: parsed?.expected_answer !== undefined && canonical(parsed.expected_answer) === canonical(gold.expected_answer),
      expected_target: parsed?.expected_target === gold.expected_target,
      expected_task_id: parsed?.expected_task_id === gold.expected_task_id,
    };
    const transport = { delivered: !transportError && received !== null,
      payload_preserved: !transportError && received !== null && canonical(received) === canonical(payload),
      task_identity_preserved: !transportError && received?.task_identity === task.source.task.task_id,
      target_preserved: !transportError && received?.target === task.source.task.target };
    const cell = { cell_id: `cell-${String(i + 1).padStart(2, '0')}-${task.id}`, task_id: task.id,
      model, route: 'native A2A loopback', prompt, prompt_sha256: hash(Buffer.from(prompt)), model_output: modelRun.stdout,
      model_output_sha256: hash(Buffer.from(modelRun.stdout)), model_exit_code: modelRun.status, model_error: modelRun.error,
      parse_error: parseError, parsed_output: parsed, field_correctness: fields, transport, transport_error: transportError,
      received_payload: received, model_error_count: Object.values(fields).filter(x => !x).length,
      transport_error_count: Object.values(transport).filter(x => !x).length, task_bank_sha256: hash(taskBytes),
      gold_status: bank.status, completed_utc: new Date().toISOString() };
    cell.status = modelRun.status !== 0 || modelRun.error ? 'model_execution_error'
      : transportError || !transport.payload_preserved ? 'transport_error'
      : Object.values(fields).every(Boolean) ? 'pass' : 'model_answer_incorrect';
    writeNew(path.join(output, 'cells', `${cell.cell_id}.json`), cell); resultCells.push(cell);
    console.log(JSON.stringify({ task_id: task.id, status: cell.status, transport: cell.transport, field_correctness: fields }));
  }
} finally { http.closeAllConnections(); await new Promise(resolve => http.close(resolve)); }
writeNew(path.join(output, 'wire.json'), wire);
const summary = { schema_version: 'boundaryx_local_llm_a2a_dev_result_v1', status: 'complete', bank: 'development/v3',
  task_bank_sha256: hash(taskBytes), gold_status: bank.status, model, route: 'native A2A loopback', allocated_tasks: resultCells.length,
  model_calls: resultCells.length, api_calls: 0, task_passes: resultCells.filter(c => c.status === 'pass').length,
  model_answer_incorrect: resultCells.filter(c => c.status === 'model_answer_incorrect').length,
  transport_errors: resultCells.filter(c => c.status === 'transport_error').length,
  model_execution_errors: resultCells.filter(c => c.status === 'model_execution_error').length,
  payloads_preserved: resultCells.filter(c => c.transport.payload_preserved).length,
  human_approved_gold: false, heldout_tasks_used: 0,
  limitation: 'Only native A2A payload transport/echo is qualified. This is a local development pilot against pending proposed gold; no MCP bridge, forbidden-effect audit, or held-out claim.', completed_utc: new Date().toISOString() };
writeNew(path.join(output, 'summary.json'), summary);
const manifestFiles = files(output).sort().filter(p => !p.endsWith('manifest.json')).map(p => ({ path: path.relative(output, p).replaceAll('\\', '/'), bytes: statSync(p).size, sha256: hash(readFileSync(p)) }));
writeNew(path.join(output, 'manifest.json'), { schema_version: 'boundaryx_file_manifest_v1', files: manifestFiles });
console.log(JSON.stringify(summary));
