// Optional maintainer tests. The distributed page has no runtime dependencies.
const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const { JSDOM } = require('jsdom');
const html = readFileSync(join(__dirname, '../apple-app-delivery/assets/Start.html'), 'utf8');

async function run() {
  const dom = new JSDOM(html, {runScripts: 'dangerously'});
  const { document, Event } = dom.window;
  const element = id => document.getElementById(id);
  const go = i => document.querySelectorAll('nav button')[i].click();
  const fill = (id, value) => {
    element(id).value = value;
    element(id).dispatchEvent(new Event('input'));
  };
  const answer = () => JSON.parse(dom.window.eval('JSON.stringify(clean(answers))'));
  const load = async text => element('load').onchange({target: {files: [{text: async () => text}]}});
  const input = 'A <b>test</b> & an estimate';
  assert.match(document.querySelector('h1').textContent, /What should/);
  fill('idea', input);
  element('next').click();
  assert.equal(element('row-watch').hidden, true);
  const watch = document.querySelector('input[value="Apple Watch"]');
  watch.click();
  assert.equal(element('row-watch').hidden, false);
  fill('watch', 'Companion');
  assert.equal(answer().watch, 'Companion');
  watch.click();
  assert.equal(answer().watch, undefined);
  go(2);
  fill('model', 'Subscription');
  fill('price', 'USD 4.99');
  fill('products', 'Monthly');
  assert.equal(answer().price, 'USD 4.99');
  fill('model', 'Free');
  assert.equal(answer().price, undefined);
  assert.equal(answer().products, undefined);
  go(3);
  for (const host of ['Base44', 'OpenAI Sites', 'Another available provider', 'Portable files only']) {
    fill('host', host);
    assert.equal(answer().host, host);
  }
  go(4);
  fill('contact', 'I will enter it in App Store Connect');
  element('next').click();
  assert.ok(element('summary').value.includes(input));
  assert.equal(document.querySelector('b'), null);
  assert.doesNotMatch(element('summary').value, /4\.99|Monthly|Companion/);
  const saved = answer();
  dom.window.confirm = () => true;
  let exported;
  dom.window.URL.createObjectURL = blob => { exported = blob; return 'blob:brief'; };
  dom.window.HTMLAnchorElement.prototype.click = function () {
    assert.equal(this.download, 'AppFactory-brief.json');
  };
  element('save').click();
  const raw = await new Promise(resolve => {
    const reader = new dom.window.FileReader();
    reader.onload = () => resolve(reader.result);
    reader.readAsText(exported);
  });
  const brief = JSON.parse(raw);
  assert.deepEqual(brief.answers, saved);
  assert.equal(brief.format, 'AppFactory brief v1');
  brief.answers.phone = '555';
  brief.answers.email = 'demo@example.org';
  await load(JSON.stringify(brief));
  assert.equal(element('idea').value, input);
  assert.deepEqual(answer(), saved);
  await load('{"answers":null}');
  assert.match(element('status').textContent, /unchanged/);
  assert.deepEqual(answer(), saved);
  go(5);
  assert.doesNotMatch(element('summary').value, /555|demo@example.org/);
  assert.match(element('summary').value, /I will enter it in App Store Connect/);
  assert.doesNotMatch(html, /localStorage|sessionStorage|fetch\(|XMLHttpRequest|<script src/);
  dom.window.close();
  console.log('Form tests passed');
}
run().catch(err => { console.error(err); process.exitCode = 1; });
