// Click-through test for the 1 Dec Script Writer final screens (flow B only).
// Run: node shoot_1dec.cjs  (needs the repo served on 127.0.0.1:8765)
const { chromium } = require('/Users/veejayatienza/.npm/_npx/9833c18b2d85bc59/node_modules/playwright');
const OUT = process.argv[2] || __dirname + '/shots-1dec';
require('fs').mkdirSync(OUT, { recursive: true });
(async () => {
  const b = await chromium.launch({ headless: true, executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', args: ['--headless=new'] });
  const ctx = await b.newContext({ viewport: { width: 1100, height: 900 }, deviceScaleFactor: 1 });
  const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(e.message)); p.on('response', r => { if (r.status() >= 400) errs.push(r.status() + ' ' + r.url().replace(/^https?:\/\/[^/]+/, '')) }); p.on('console', m => { if (m.type() === 'error' && !/favicon\.ico/.test(m.location().url || '')) errs.push(m.text()) });
  const ok = []; const chk = (n, c) => ok.push([n, !!c]);
  const shot = n => p.screenshot({ path: OUT + '/' + n + '.png' });
  const vis = s => p.evaluate(s => { const e = document.querySelector(s); return !!e && getComputedStyle(e).display !== 'none' && e.offsetParent !== null }, s);
  const onView = () => p.evaluate(() => (document.querySelector('.view.on') || {}).id);
  await p.goto('http://127.0.0.1:8765/script-writer-flow/index.html'); await p.waitForTimeout(600);
  await shot('01-home');
  chk('no A/B hook switch', !(await p.$('.hkm')));
  chk('no Choose a Hook view', !(await p.$('#v-hook')));
  chk('side notes: What changed for Lester', await p.evaluate(() => /What changed for Lester \(1 Dec\)/.test(document.querySelector('.side').textContent)));
  chk('finder chips = 7 products', await p.evaluate(() => document.querySelectorAll('#fdef .chip').length === 7));
  chk('write chips = 7 products', await p.evaluate(() => [...document.querySelectorAll('#pchips .chip')].map(c => c.textContent).join('|') === 'Lip oil|Moisturizer|Pilates|Crocs|Owala|Rhode beauty|Nike'));
  chk('no Most saved section', await p.evaluate(() => !/Most saved/.test(document.querySelector('#v-home').textContent)));
  chk('live sections after Searched by creators like you', await p.evaluate(() => { const t = document.querySelector('#v-home').textContent; const a = t.indexOf('Searched by creators like you'); return a > 0 && ['New Breakouts this week','Your TikTok','Recent searches','Recent analyses','Recent scripts'].every(h => t.indexOf(h) > a) }));
  // finder expands
  await p.click('#fq'); await p.waitForTimeout(400); await shot('02-finder-open');
  chk('finder lifts', await p.evaluate(() => document.querySelector('#fcard').classList.contains('lift')));
  chk('finder open shows 7 chips', await p.evaluate(() => document.querySelectorAll('#fpop .chip').length === 7));
  await p.click('#fclose'); await p.waitForTimeout(200);
  // write card expands the same way
  await p.click('#prod'); await p.waitForTimeout(400); await shot('03-write-open');
  chk('write card lifts', await p.evaluate(() => document.querySelector('#wcard').classList.contains('lift')));
  chk('write card dim + Close', (await vis('#wdim')) && (await vis('#wclose')));
  await p.click('#wclose'); await p.waitForTimeout(200);
  chk('write card closes', await p.evaluate(() => !document.querySelector('#wcard').classList.contains('lift')));
  // questions + defaults
  await p.click('#prod'); await p.fill('#prod', 'lip oil'); await p.click('#pgo'); await p.waitForTimeout(500);
  await shot('04-questions');
  chk('write card closed when sheet opens', await p.evaluate(() => !document.querySelector('#wcard').classList.contains('lift')));
  const def = await p.evaluate(() => ['len', 'film', 'tone'].map(q => (document.querySelector('[data-q=' + q + '] .chip.on') || {}).textContent));
  chk('defaults 45s / Surprise me / Surprise me', def.join('|') === '45s|Surprise me|Surprise me');
  chk('button says Write my script', await p.evaluate(() => document.querySelector('#write').textContent === 'Write my script'));
  await p.click('[data-q=film] .chip:nth-child(2)'); await p.waitForTimeout(100);
  chk('tapping another film chip replaces Surprise me', await p.evaluate(() => [...document.querySelectorAll('[data-q=film] .chip.on')].map(c => c.textContent).join('|') === 'Talking to camera'));
  await p.click('[data-q=film] .chip:nth-child(1)'); await p.waitForTimeout(100);
  // write: writing screen then script, no hook step
  await p.click('#write'); await p.waitForTimeout(700);
  chk('writing screen after questions', (await onView()) === 'v-writing');
  await shot('05-writing');
  await p.waitForTimeout(1900);
  chk('writing screen = live mixer bowl (ingredients dropped, stirring)', await p.evaluate(() => !!document.querySelector('#v-writing .sc-bowl .dish') && document.querySelectorAll('#v-writing .sc-bowl .sc-gch').length === 3 && document.querySelectorAll('#v-writing .sc-gl li').length === 5));
  await shot('05b-writing-bowl');
  await p.waitForTimeout(4300);
  chk('script page with a hook picked', (await onView()) === 'v-out' && await p.evaluate(() => (document.querySelector('#obody .sc-hookc .sc-q1') || {}).textContent.length > 3));
  await shot('06-script');
  const eds = await p.evaluate(() => [...document.querySelectorAll('#obody .sc-ed')].map(b => b.dataset.ed).join('|'));
  chk('one pencil per section (hook|body|cta)', eds === 'hook|body|cta');
  chk('no per-line pencils', await p.evaluate(() => !document.querySelector('#obody .sc-step .sc-ed')));
  const cols = await p.evaluate(() => ['.sc-hookc', '.sc-bodyc', '.sc-ctac'].map(s => getComputedStyle(document.querySelector('#obody ' + s + ' .sc-ph b')).color));
  chk('3 different section label colors', new Set(cols).size === 3);
  chk('picked chips show Surprise me', await p.evaluate(() => /Filming: Surprise me/.test(document.querySelector('#obody .lv-ing').textContent)));
  chk('3 rewrites left', await p.evaluate(() => /3 of 3 rewrites left/.test(document.querySelector('#obody .sc-rw').textContent)));
  // change the hook -> writing screen -> new hook, 2 left, undo
  const h0 = await p.evaluate(() => document.querySelector('#obody .sc-hookc .sc-q1').textContent);
  await p.click('#obody .sc-ed[data-ed=hook]'); await p.waitForTimeout(500); await shot('07-change-hook');
  const nOps = await p.evaluate(() => document.querySelectorAll('.lvs .sc-ho').length);
  chk('Change the hook: current + 4 types', nOps === 5);
  chk('Show new hooks button', await p.evaluate(() => !!document.querySelector('.lvs .lvmore')));
  { const seen = new Set(await p.evaluate(() => [...document.querySelectorAll('.lvs .sc-ho:not(:first-child)')].map(e => e.textContent)));
    for (let i = 0; i < 2; i++) { await p.click('.lvs .lvmore'); await p.waitForTimeout(250); (await p.evaluate(() => [...document.querySelectorAll('.lvs .sc-ho:not(:first-child)')].map(e => e.textContent))).forEach(t => seen.add(t)); }
    chk('12 hooks: 4 + 2 refreshes of 4, then the button stops', seen.size === 12 && await p.evaluate(() => document.querySelector('.lvs .lvmore').disabled && /0 of 2 left/.test(document.querySelector('.lvs .lvmore').textContent))); }
  await p.click('.lvs .sc-ho[data-i="2"]'); await p.click('.lvs .b1'); await p.waitForTimeout(500);
  chk('hook change goes to writing screen', (await onView()) === 'v-writing' && await p.evaluate(() => /Rewriting/.test(document.querySelector('#wtitle').textContent)));
  await p.waitForTimeout(4300);
  const h1 = await p.evaluate(() => document.querySelector('#obody .sc-hookc .sc-q1').textContent);
  chk('new hook on the script', (await onView()) === 'v-out' && h1 !== h0);
  chk('2 rewrites left after hook change', await p.evaluate(() => /2 of 3 rewrites left/.test(document.querySelector('#obody .sc-rw').textContent)));
  chk('Undo line shows', await vis('#lvundo'));
  await shot('08-after-rewrite');
  await p.click('#lvundo'); await p.waitForTimeout(300);
  chk('Undo brings the old hook back', (await p.evaluate(() => document.querySelector('#obody .sc-hookc .sc-q1').textContent)) === h0);
  // body edit -> full rewrite
  await p.click('#obody .sc-ed[data-ed=body]'); await p.waitForTimeout(400); await shot('09-edit-body');
  chk('body sheet shows every body line', await p.evaluate(() => document.querySelectorAll('.lvs .sc-sfq p').length === document.querySelectorAll('#obody .sc-step').length));
  chk('body sheet button = Rewrite my script', await p.evaluate(() => document.querySelector('.lvs .b1').textContent === 'Rewrite my script'));
  chk('body sheet has no chips', await p.evaluate(() => !document.querySelector('.lvs .sc-sform .sc-pick')));
  await p.fill('.lvs .sc-ta', 'more about the texture'); await p.click('.lvs .b1'); await p.waitForTimeout(500);
  chk('body edit goes to writing screen', (await onView()) === 'v-writing');
  await p.waitForTimeout(4300);
  chk('1 rewrite left after body edit', await p.evaluate(() => /1 of 3 rewrites left/.test(document.querySelector('#obody .sc-rw').textContent)));
  // CTA edit
  await p.click('#obody .sc-ed[data-ed=cta]'); await p.waitForTimeout(400);
  chk('CTA sheet opens', await p.evaluate(() => /Edit the call to action/.test(document.querySelector('.lvs h2').textContent)));
  await p.click('.lvs .scrim', { position: { x: 20, y: 20 } }); await p.waitForTimeout(200);
  // whole rewrite uses the last one
  await p.click('#lvrew'); await p.waitForTimeout(400); await shot('09b-rewrite-popup');
  chk('Rewrite the whole script opens pop-up with 6 picks', await p.evaluate(() => /Rewrite the whole script/.test(document.querySelector('.lvs h2').textContent) && document.querySelectorAll('.lvs .sc-pick .chip').length === 6 && !!document.querySelector('.lvs textarea[placeholder="Or say it in your words"]')));
  chk('Rewrite pop-up button disabled until a pick', await p.evaluate(() => document.querySelector('.lvs .b1').disabled));
  await p.click('.lvs .sc-pick .chip:nth-child(2)'); await p.waitForTimeout(150);
  await p.click('.lvs .b1'); await p.waitForTimeout(4800);
  chk('Rewrite the whole script -> 0 left', await p.evaluate(() => /0 of 3 rewrites left/.test(document.querySelector('#obody .sc-rw').textContent)));
  // Script tab
  await p.click('#lvback'); await p.waitForTimeout(300);
  await p.click('#v-home .tabnav span[data-t=script]'); await p.waitForTimeout(400); await shot('10-script-tab');
  chk('Script tab view', (await onView()) === 'v-script');
  chk('Script tab: no search / Breakout Finder', await p.evaluate(() => !/Breakout Finder|Search a product|Find breakouts/i.test(document.querySelector('#v-script').textContent)));
  chk('Script tab: Brief Buddy inside the idea bar', await p.evaluate(() => !!document.querySelector('#v-script .sbar #sbud')));
  await p.click('#sbud'); await p.waitForTimeout(500); await shot('11-script-tab-brief');
  chk('Brief Buddy opens questions with the brief box', (await vis('#sheet')) && (await vis('#bblock')));
  await p.click('#sclose'); await p.waitForTimeout(400);
  await p.fill('#sidea', 'water bottle'); await p.click('#sgo'); await p.waitForTimeout(500);
  chk('idea bar opens questions on the Script tab', (await onView()) === 'v-script' && (await vis('#sheet')));
  await p.click('#write'); await p.waitForTimeout(4900);
  chk('fresh script from Script tab: 3 rewrites, no Undo', (await onView()) === 'v-out' && await p.evaluate(() => /3 of 3/.test(document.querySelector('#obody .sc-rw').textContent) && !document.querySelector('#lvundo')));
  // phone width
  await p.setViewportSize({ width: 390, height: 844 }); await p.goto('http://127.0.0.1:8765/script-writer-flow/index.html'); await p.waitForTimeout(500);
  await shot('12-phone-home');
  chk('no horizontal scroll at 390', await p.evaluate(() => document.documentElement.scrollWidth <= 391));
  chk('no page errors', errs.length === 0);
  // desktop at 1440x900 (shoot_desk.cjs)
  (await require('./shoot_desk.cjs').run(b, OUT)).forEach(x => ok.push(x));
  ok.forEach(([n, c]) => console.log((c ? 'PASS ' : 'FAIL ') + n));
  console.log(ok.filter(x => x[1]).length + '/' + ok.length, errs.length ? 'ERRORS: ' + errs.join(' | ') : '');
  await b.close();
})();
