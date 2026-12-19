import { strict as assert } from 'node:assert';
import { test } from 'node:test';
import { config } from '../config';
import { modelParams } from '../grade';

test('the default model is not one OpenAI retires on 2027-01-14', () => {
  const before = process.env.SC_MODEL;
  delete process.env.SC_MODEL;
  try {
    assert.ok(!/^gpt-4/.test(config().model), config().model);
  } finally {
    if (before !== undefined) process.env.SC_MODEL = before;
  }
});

test('a GPT-6 model gets max_completion_tokens with reasoning headroom, never max_tokens', () => {
  const p = modelParams('gpt-6-luna') as Record<string, unknown>;
  assert.equal(p.model, 'gpt-6-luna');
  assert.equal(p.reasoning_effort, 'low');
  assert.equal(p.max_completion_tokens, 7200);
  assert.ok(!('max_tokens' in p));
  assert.ok(!('temperature' in p));
});

test('a gpt-4 model named in SC_MODEL keeps the old request shape', () => {
  assert.deepEqual(modelParams('gpt-4o-mini'), { model: 'gpt-4o-mini', max_tokens: 1200 });
});
