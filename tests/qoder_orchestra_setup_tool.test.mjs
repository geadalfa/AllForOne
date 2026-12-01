import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const ROOT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const TOOL = path.join(ROOT, 'tools', 'qoder_orchestra_setup.py');
const AGENTS = ['orchestrator', 'architect', 'explorer', 'executor', 'tester', 'verifier', 'reviewer', 'security-reviewer'];
const EVENTS = ['SessionStart', 'UserPromptSubmit', 'SubagentStart', 'SubagentStop', 'Stop'];
const python = spawnSync('python3', ['--version'], { encoding: 'utf8' });

function fixture() {
  const home = fs.mkdtempSync(path.join(os.tmpdir(), 'orchestra-verify-'));
  const agentsDir = path.join(home, 'agents');
  fs.mkdirSync(agentsDir, { recursive: true });
  for (const name of AGENTS) {
    fs.writeFileSync(path.join(agentsDir, `${name}.md`), `---\nname: ${name}\n---\n<!-- qoder-orchestra:managed -->\n`, 'utf8');
  }
  const hooks = {};
  for (const event of EVENTS) {
    hooks[event] = [{ hooks: [{ type: 'command', command: '"/usr/bin/node" "/tmp/qoder-orchestra/hooks/x.mjs"' }] }];
  }
  fs.writeFileSync(path.join(home, 'settings.json'), JSON.stringify({ hooks }, null, 2), 'utf8');
  const cache = path.join(home, 'plugins', 'cache', 'local', 'qoder-orchestra', '0.3.0');
  fs.mkdirSync(path.join(cache, '.qoder-plugin'), { recursive: true });
  fs.writeFileSync(path.join(cache, '.qoder-plugin', 'plugin.json'), JSON.stringify({ name: 'qoder-orchestra', version: '0.3.0' }), 'utf8');
  fs.mkdirSync(path.join(home, 'orchestra', 'sessions'), { recursive: true });
  fs.writeFileSync(path.join(home, 'orchestra', 'sessions', 'abc.session-start'), new Date().toISOString(), 'utf8');
  return home;
}

function runVerify(home) {
  return spawnSync('python3', [TOOL, 'verify', '--qoder-home', home], { encoding: 'utf8' });
}

test('verify passes for a complete installation', { skip: python.error ? 'python3 not available' : false }, () => {
  const home = fixture();
  const result = runVerify(home);
  assert.equal(result.status, 0, result.stderr || result.stdout);
  assert.match(result.stdout, /PASS {2}agents: 8 user agents installed/);
  assert.match(result.stdout, /PASS {2}hooks: 5 events registered/);
  assert.match(result.stdout, /PASS {2}plugin: qoder-orchestra cache present/);
});

test('verify fails when a hook event is missing', { skip: python.error ? 'python3 not available' : false }, () => {
  const home = fixture();
  const settings = JSON.parse(fs.readFileSync(path.join(home, 'settings.json'), 'utf8'));
  delete settings.hooks.Stop;
  fs.writeFileSync(path.join(home, 'settings.json'), JSON.stringify(settings, null, 2), 'utf8');
  const result = runVerify(home);
  assert.equal(result.status, 1);
  assert.match(result.stdout, /FAIL {2}hooks: 5 events registered/);
  assert.match(result.stdout, /Stop/);
});

test('verify reports missing agents', { skip: python.error ? 'python3 not available' : false }, () => {
  const home = fixture();
  fs.rmSync(path.join(home, 'agents', 'verifier.md'));
  const result = runVerify(home);
  assert.equal(result.status, 1);
  assert.match(result.stdout, /FAIL {2}agents/);
  assert.match(result.stdout, /verifier/);
});