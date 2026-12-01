#!/usr/bin/env python3
"""Builds script-writer-flow/index.html: a clickable prototype of
Home v5 > Write a script pop-up > writing > script output (11 layouts).
Layout markup is pulled as-is from script-output-2026-11-25/index.html,
so the prototype stays identical to the reviewed mockups."""
import re, json, os, html

SRC = os.path.expanduser('~/Documents/Agentic System/ugc-breakouts-handover-2026-10-16')
OUT_SRC = os.path.join(SRC, 'script-output-2026-11-25/index.html')
HERE = os.path.dirname(os.path.abspath(__file__))

src = open(OUT_SRC).read()
css_out = re.search(r'<style>(.*?)</style>', src, re.S).group(1)

# --- pull every layout: label, scr inner, bar ---
blocks = re.findall(r'<div><div class="label">(\d+)\. ([^<]+)</div>\s*<div class="phone"><div class="scr"[^>]*>(.*?)</div><div class="bar">(.*?)</div></div>\s*<div class="note">', src, re.S)
layouts = {}
for num, label, inner, bar in blocks:
    n = int(num)
    if n == 0:
        shared = inner
        continue
    # drop the per-layout top/title/meta (the prototype renders one shared header)
    body = re.split(r'</div></div>\s*\n', inner, maxsplit=0)
    m = re.search(r'<div class="meta">.*?</div></div>\n', inner, re.S)
    head_end = m.end()
    meta = m.group(0)
    lay = re.search(r'<div class="tag lay">([^<]+)</div>', meta).group(1)
    fixed = re.search(r'<div class="tag len">([^<]+)</div>', meta)
    layouts[n] = {
        'label': label.strip(),
        'tag': lay,
        'fixedLen': fixed.group(1) if fixed else None,
        'body': inner[head_end:].strip(),
        'bar': bar.strip(),
    }
assert sorted(layouts) == list(range(1, 12)), sorted(layouts)

# shared top part (screen 0): Built from + 3 hook groups
hooks_html = shared[shared.index('<div class="from">'):].strip().replace('Spoken hooks', 'Question').replace('Visual hooks', 'Bold claim').replace('Text only hooks', 'Storytime')

# hook pools for "3 new": only copy that already exists in the mockups
spoken_all = ["Watch what one coat does in daylight", "I keep this one in every bag", "This is the lip oil I reach for first",
              "Does this lip oil last from breakfast to dinner?", "How I get glossy lips that don't feel sticky.", "3 things I like about this lip oil."]
visual_all = ["Cap off, close to the mic", "Bare lips, then one swipe", "Swatch on the hand, then the lips",
              "Left side gloss, right side lip oil.", "Wand out, one slow swipe", "Press lips together, close up"]
text_all = ["POV: you found a lip oil that isn't sticky", "the only lip step I keep", "lip oil, one swipe, daylight",
            "glossy, not heavy", "no sticky feel", "nothing sticks"]

import sys
sys.path.insert(0, HERE)
from samples import SETS as _SETS, GENERIC as _GEN, LIP as _LIPX
_STRUCT = {'✎','SAY','Clip:','Shot:','Scene:','HOOK · SPOKEN','HOOK · VISUAL','HOOK · TEXT ONLY','Shorter','Punchier','More like me','Redo','Open in teleprompter','SETUP','VERDICT','VERDICT A','VERDICT B','HOOK','PROBLEM','PRODUCT','PROOF','CTA','BODY','END','COVER','✓','+ add it','must-say ✓','MUST-SAY (FROM THE BRIEF)'}
_PAT = re.compile(r'^(\d+|\d+ OF \d+|\d+ TO \d+ S|CHECK IN · .*|BEAT \d+|SLIDE \d+|[AB] · (AN HOUR LATER|AFTER LUNCH))$')
def _split_body(body):
    parts = re.split(r'(<[^>]+>)', body); out = []; content = []
    for part in parts:
        t = part.strip()
        if part.startswith('<') or not t or t in _STRUCT or _PAT.match(t):
            out.append(part); continue
        lead = part[:len(part) - len(part.lstrip())]; trail = part[len(part.rstrip()):]
        out.append(lead + '{{%d}}' % len(content) + trail); content.append(html.unescape(t))
    return ''.join(out), content
_lip = {}
for _n in range(1, 12):
    layouts[_n]['tpl'], _lip[_n] = _split_body(layouts[_n]['body'])
SETS_JS = {'lip oil': {'L': _lip, 'hooks': {'spoken': spoken_all, 'visual': visual_all, 'text': text_all}, 'h2': _LIPX['hooks2'], 'x': _LIPX['extra']}}
for _k, _v in _SETS.items():
    SETS_JS[_k] = {'L': _v['layouts'], 'hooks': _v['hooks'], 'h2': _v['hooks2'], 'x': _v['extra']}
GEN_JS = {'L': _GEN['layouts'], 'hooks': _GEN['hooks'], 'h2': _GEN['hooks2'], 'x': _GEN['extra']}
for _k, _v in list(SETS_JS.items()) + [('generic', GEN_JS)]:
    for _n in range(1, 12):
        assert len(_v['L'][_n]) == len(_lip[_n]), (_k, _n, len(_v['L'][_n]), len(_lip[_n]))
    for _g in ('spoken', 'visual', 'text'):
        assert len(_v['hooks'][_g]) == 6, (_k, _g)

def scope(css, prefix):
    out = []
    for rule in re.findall(r'([^{}]+)\{([^{}]*)\}', css):
        sel, body = rule
        sel = sel.strip()
        if sel.startswith(':root') or sel == '*' or sel == 'body':
            continue
        sels = ','.join(prefix + ' ' + s.strip() for s in sel.split(','))
        out.append(sels + '{' + body + '}')
    return '\n'.join(out)

home_css = r'''
.logo{font-weight:800;font-size:17px}.logo b{color:#1FB2C2;font-weight:800}
.hi{font-size:14px;color:var(--mute);margin-top:10px}
h1{font-size:30px;font-weight:800;letter-spacing:-.8px;line-height:1.08;margin:4px 0 22px}
.card{border-radius:20px;padding:20px;margin-bottom:20px}
.card.p{background:var(--pink);border:1.5px solid var(--pinkb)}
.card.t{background:var(--teal);border:1.5px solid var(--tealb)}
.ct{font-size:20px;font-weight:800;letter-spacing:-.4px}
.cs{font-size:13px;color:var(--mute);margin:4px 0 14px}
.box{background:#fff;border-radius:14px;display:flex;align-items:center;padding:6px 6px 6px 14px;gap:10px;border:1.5px solid #fff}
.box.ton{border-color:var(--tealx)}
.box input{flex:1;min-width:0;font:inherit;font-size:15px;border:0;outline:0;background:transparent;color:var(--ink);font-weight:600}
.box input::placeholder{color:#9A918C;font-weight:400}
.go{width:38px;height:38px;border-radius:10px;display:grid;place-items:center;color:#fff;font-weight:800;flex:none;cursor:pointer}
.go.r{background:var(--red)}.go.g{background:var(--tealx)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.chip{background:#fff;border:1px solid var(--line);font-size:13px;font-weight:600;padding:6px 10px;border-radius:9px}
.chip.on{background:var(--tealx);color:#fff;border-color:var(--tealx)}
.alt{font-size:12.5px;color:var(--mute);margin-top:12px}.alt a{color:var(--ink);font-weight:700;text-decoration:underline;text-underline-offset:2px}
.sec{margin-top:2px}
.sh{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:8px}
.sh h2{font-size:18px;font-weight:800;letter-spacing:-.3px}.sh span{font-size:12px;color:var(--mute)}
.list{background:#fff;border-radius:16px;border:1px solid var(--line)}
.li{display:flex;align-items:center;gap:10px;padding:11px 14px;border-top:1px solid var(--line)}.li:first-child{border-top:0}
.n{width:18px;font-size:13px;font-weight:800;color:var(--mute)}
.lt{flex:1;font-size:15px;font-weight:700}.lm{font-size:12px;color:var(--mute);font-weight:500}
.up{font-size:12px;font-weight:700;color:#178A4C}
.nav{position:absolute;bottom:0;left:0;right:0;height:72px;background:#fff;border-top:1px solid var(--line);display:flex;justify-content:space-around;align-items:center;font-size:11px;font-weight:600;color:var(--mute);z-index:1}
.nav b{color:var(--ink)}
.sml{font-size:12.5px;font-weight:700;color:var(--mute);margin:14px 2px 6px}
.sml.s{font-size:11px;font-weight:600;color:#8C827D;letter-spacing:.1px}
.box.on{border-color:var(--red)}
.chip.add{border-style:dashed;color:var(--mute)}
.chip,.btn,.go,.x,.li,.sg,.more,.th{transition:transform .15s var(--ease),background .2s,box-shadow .2s,border-color .2s}
.chip:active,.btn:active,.go:active,.x:active,.more:active,.th:active{transform:scale(.98)}
.li:active,.sg:active{transform:scale(.99)}
.card.p{transition:box-shadow .3s var(--ease)}
.card.p.lift{box-shadow:var(--sh-2)}
.card.t{transition:box-shadow .3s var(--ease)}
.card.t.lift{box-shadow:var(--sh-2)}
.sbar{background:#fff;border-radius:14px;border:1.5px solid var(--tealx);padding:12px 12px 10px}
.sbar textarea{display:block;width:100%;font:inherit;font-size:17px;font-weight:600;border:0;outline:0;resize:none;background:transparent;color:var(--ink);line-height:1.35}
.sbar textarea::placeholder{color:#9A918C;font-weight:500}
.sbrow{display:flex;align-items:center;gap:10px;margin-top:8px;border-top:1px solid var(--line);padding-top:10px}
.bbud{display:flex;align-items:center;gap:10px;cursor:pointer;font-size:14px;font-weight:800;line-height:1.2}
.bbud .bi{width:32px;height:32px;border-radius:8px;background:var(--tsoft);color:var(--tealx);display:grid;place-items:center;font-size:10.5px;font-weight:800;flex:none}
.bbud small{display:block;font-size:12px;color:var(--mute);font-weight:600}
.sbrow .go{margin-left:auto}
.pin{animation:s3pop .35s ease both;animation-delay:calc(var(--k,0)*40ms)}
.ris{animation:rise .3s var(--ease) both}
.tabnav span{cursor:pointer;padding:8px 6px}.tabnav span.on{color:var(--ink);font-weight:800}
.bbrief{display:flex;align-items:center;gap:12px;margin-top:12px;background:#fff;border:1.5px solid var(--ink);border-radius:14px;padding:11px 12px;cursor:pointer}
.bbrief .bi{width:36px;height:36px;border-radius:8px;background:var(--tsoft);color:var(--tealx);display:grid;place-items:center;font-size:11px;font-weight:800;flex:none}
.bbrief b{display:block;font-size:15px}.bbrief small{display:block;font-size:12.5px;color:var(--mute);font-weight:600;margin-top:1px}.bbrief .chev{margin-left:auto;font-weight:800;color:var(--mute)}
.bbrief:active{transform:scale(.98)}
.bblock{background:var(--tsoft);border-radius:12px;padding:12px;margin-bottom:12px}
.bblock textarea{width:100%;box-sizing:border-box}
.bup{display:inline-block;margin-top:8px;font-size:13px;font-weight:700;text-decoration:underline;cursor:pointer;position:relative}.bup input{position:absolute;inset:0;opacity:0;cursor:pointer}
.bfile{display:none;margin-top:8px;align-items:center;gap:8px;background:#fff;border:1px solid var(--line);border-radius:9px;padding:6px 10px;font-size:13px;font-weight:600}
.bfile.on{display:inline-flex}.bfile .rm{color:var(--mute);cursor:pointer;font-weight:700}
.ctax{display:none;margin-top:8px}
.same{margin-top:18px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px}
.same b{display:block;font-size:18px;font-weight:800}.same span{display:block;margin-top:6px;font-size:14px;color:var(--mute);line-height:1.45}
.qrow{display:flex;align-items:center;gap:8px;margin-top:6px;font-size:14px;color:var(--mute);font-weight:600}.qrow b{color:var(--ink)}.qrow .qel{margin-left:auto;font-variant-numeric:tabular-nums}
.qh{font-size:28px;line-height:1.12;letter-spacing:-.025em;font-weight:800;margin:10px 0 12px}
.qsteps{list-style:none;margin:0 0 14px;padding:0;display:grid;gap:8px}
.qsteps li{display:flex;align-items:center;gap:10px;font-size:14px;font-weight:700;color:var(--soft)}
.qsteps li .d{width:18px;height:18px;border-radius:50%;border:2px solid #D6CDC5;display:grid;place-items:center;font-size:10px;color:#fff;flex:none;transition:all .2s var(--ease)}
.qsteps li.qon{color:var(--ink)}.qsteps li.qon .d{border-color:var(--tealx)}
.qsteps li.qok{color:var(--ink)}.qsteps li.qok .d{background:var(--tealx);border-color:var(--tealx)}
.qstats{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:12px}
.qstats div{background:#fff;border:1px solid var(--hair);border-radius:10px;padding:10px}
.qstats b{display:block;font-size:24px;font-weight:800;font-variant-numeric:tabular-nums;letter-spacing:-.02em}.qstats small{font-size:12.5px;color:var(--mute);font-weight:600}
.qfeedw{position:relative;height:250px;overflow:hidden;border-radius:12px;background:#fff;border:1px solid var(--hair)}
.qfeedw:after{content:"";position:absolute;left:0;right:0;bottom:0;height:60px;background:linear-gradient(transparent,#fff);pointer-events:none}
.qfeed{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;padding:8px;animation:qscroll 6s linear infinite}
@keyframes qscroll{from{transform:translateY(0)}to{transform:translateY(-50%)}}
.qtile{position:relative;height:96px;border-radius:8px;transition:opacity .3s var(--ease),box-shadow .3s var(--ease)}
.qtile i{position:absolute;left:6px;bottom:6px;right:22px;height:5px;border-radius:3px;background:rgba(255,255,255,.7)}
.qtile.no{opacity:.28}
.qtile.hit{box-shadow:0 0 0 3px var(--tealx)}
.qtile .ok{position:absolute;top:5px;right:5px;width:18px;height:18px;border-radius:50%;background:var(--tealx);color:#fff;font-size:10px;font-weight:800;display:grid;place-items:center;opacity:0;transform:scale(.6)}
.qtile.hit .ok{animation:settle .16s var(--out) both}
.qscan{position:absolute;left:0;right:0;height:2px;background:var(--tealx);box-shadow:0 0 10px 2px rgba(11,123,127,.35);z-index:3;animation:qline 1.4s cubic-bezier(.4,0,.2,1) infinite}
@keyframes qline{0%{top:0;opacity:1}90%{opacity:1}100%{top:100%;opacity:0}}
.qdone{display:none;margin-top:14px}.qdone.on{display:block;animation:rise .3s var(--ease) both}
.qdone h3{margin:0 0 10px;font-size:22px;font-weight:800}
#detail .q2{animation:rise .35s var(--ease) both;animation-delay:calc(var(--k,0)*40ms)}
#brief{animation:rise .3s var(--ease) both}
.lift{position:relative;z-index:3}
.fhead{display:flex;justify-content:space-between;align-items:center}
.sug{background:#fff;border-radius:14px;border:1px solid var(--line);margin-top:10px}
.sg{display:flex;gap:10px;align-items:center;padding:11px 14px;border-top:1px solid var(--line);font-size:15px;cursor:pointer}.sg:first-child{border-top:0}
.sg em{font-style:normal;font-weight:800}.sg small{margin-left:auto;font-size:12px;color:var(--mute)}
.thumbs{display:flex;gap:8px;margin-top:8px}
.th{flex:1;height:128px;border-radius:12px;position:relative;overflow:hidden;cursor:pointer}
.th span{position:absolute;left:6px;bottom:6px;font-size:11px;font-weight:700;color:#fff;background:rgba(0,0,0,.55);padding:2px 6px;border-radius:6px}
.hnote{font-size:13px;color:var(--mute);margin:8px 2px 0;line-height:1.45}
.sec2{margin-top:26px}
.li,.chip{cursor:pointer}
.nav span{cursor:pointer}
.q2{background:#fff;border-radius:16px;border:1px solid var(--line);padding:14px;margin-bottom:10px}
.qt{font-size:14.5px;font-weight:800;margin-bottom:8px}.qt i{font-style:normal;font-weight:500;color:var(--mute);font-size:12.5px;margin-left:4px}
.q2 .chips{margin-top:0;gap:6px}
.q2 textarea,.q2 input.tx{width:100%;font:inherit;font-size:14px;border:1px solid var(--line);border-radius:10px;padding:8px 10px;resize:none;background:#FBF9F7}
.more{display:flex;justify-content:space-between;font-size:14px;font-weight:700;padding:13px 14px;background:#fff;border-radius:14px;border:1px dashed #CFC6BF;margin-bottom:10px;cursor:pointer}
.btn{flex:1;text-align:center;font-weight:800;font-size:15px;padding:14px;border-radius:14px;cursor:pointer}
.btn.g{background:var(--tealx);color:#fff}.btn.o{background:#fff;border:1.5px solid var(--ink)}
.dim{position:absolute;inset:0;background:rgba(23,19,18,.42);z-index:2}
.x{font-size:13px;font-weight:700;color:var(--mute);background:#fff;border:1px solid var(--line);border-radius:999px;padding:4px 10px;cursor:pointer}
.sheet{position:absolute;left:0;right:0;bottom:0;top:96px;background:var(--bg);border-radius:26px 26px 0 0;z-index:4;padding:10px 18px 0;box-shadow:0 -8px 30px rgba(0,0,0,.18);display:flex;flex-direction:column;animation:up .38s var(--ease) both}
.sheet.closing{animation:down .26s var(--ease) both}
.dim{animation:fade .25s both}
.dim.closing{animation:fadeout .22s both}
.sbody{flex:1;overflow-y:auto;padding-bottom:12px}
.grab{width:44px;height:5px;border-radius:9px;background:#CFC6BF;margin:0 auto 12px}
.shead{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}
.shead h1{font-size:26px;margin:0}
.scta{display:flex;gap:8px;padding:10px 0 22px}
'''

page = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>UGCB Script Writer flow</title>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
:root{--bg:#F4F0EC;--ink:#171312;--mute:#6B625E;--line:#E6DFD9;--pink:#FFE6E8;--pinkb:#F7C3C9;--red:#D92D48;--teal:#E1F1F2;--tealb:#B7DCDF;--tealx:#0F7A7C;--ok:#178A4C;
 --ease:cubic-bezier(.2,.8,.2,1);--out:cubic-bezier(.2,.7,.2,1);--snap:cubic-bezier(.3,0,.15,1);--sh-2:0 6px 24px rgba(23,19,18,.12);--track:#ECE5DF;--hair:#E8E0D9;--soft:#9A908A;--tsoft:#E2F3F3}
/* motion: UB 3.1 (--ease, up, fade, rise, slidein, s3pop, press, toast) + magic-moments-v2 (--out, --snap, processing beat, rv, unroll, settle). See handover notes script-writer-flow-motion-notes-2026-11-25.md */
@keyframes up{from{transform:translateY(100%)}}
@keyframes down{to{transform:translateY(100%)}}
@keyframes fade{from{opacity:0}}
@keyframes fadeout{to{opacity:0}}
@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
@keyframes slidein{from{opacity:0;transform:translateX(28px)}to{opacity:1;transform:none}}
@keyframes s3pop{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}
@keyframes rv{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@keyframes unroll{from{clip-path:inset(0 0 100% 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes settle{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:none}}
@keyframes fill{from{transform:scaleX(0)}to{transform:none}}
@keyframes on{from{opacity:0}to{opacity:1}}
@keyframes ink{from{color:var(--soft)}to{color:var(--ink)}}
@keyframes read{from{opacity:.4;filter:grayscale(1)}to{opacity:1;filter:none}}
@keyframes scan{0%{opacity:1;top:0}92%{opacity:1}100%{opacity:0;top:100%}}
*{box-sizing:border-box;margin:0;padding:0}
html,body{overflow-x:hidden}
body{background:#E9E3DD;font-family:"Plus Jakarta Sans",system-ui,sans-serif;color:var(--ink);padding:24px 16px}
.wrap{display:flex;gap:28px;justify-content:center;align-items:flex-start;flex-wrap:wrap}
body.embed{padding:0;background:transparent}body.embed .side{display:none}body.embed .phone{height:844px}
.side{max-width:330px;font-size:13.5px;line-height:1.5;color:var(--mute)}
.side h3{font-size:20px;font-weight:800;color:var(--ink);letter-spacing:-.3px;margin-bottom:6px}
.side p{margin-bottom:10px}
.hkm{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px 4px;margin:10px 0 14px}.hkm button{display:block;width:100%;text-align:left;background:#fff;border:1.5px solid var(--line);border-radius:9px;padding:8px 10px;font:700 13px inherit;color:var(--ink);margin:0 0 6px;cursor:pointer}.hkm button.on{background:var(--ink);color:#fff;border-color:var(--ink)}.hkm p{font-size:12.5px;margin:4px 0 6px}
.side .lbl{font-size:12px;font-weight:800;color:var(--ink);margin:14px 0 6px}
.lays{display:flex;flex-wrap:wrap;gap:6px}
.chg{margin:0 0 12px 18px;font-size:13px;line-height:1.45}.chg li{margin-bottom:4px}
.lays button{font:inherit;font-size:12.5px;font-weight:700;background:#fff;border:1px solid var(--line);border-radius:8px;padding:5px 8px;cursor:pointer;color:var(--ink)}
.lays button.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.restart{font:inherit;font-size:12.5px;font-weight:700;background:none;border:0;text-decoration:underline;cursor:pointer;color:var(--ink);margin-top:12px}
.phone{width:390px;max-width:100%;height:min(844px,calc(100dvh - 48px));background:var(--bg);border-radius:36px;border:10px solid #171312;overflow:hidden;position:relative}
.view{position:absolute;inset:0;display:none}
.view.on{display:block}
.view.enter>.scr,.view.enter>.proc{animation:slidein .4s var(--ease) backwards}
.view.back>.scr{animation:fade .2s backwards}
.scr{height:100%;overflow-y:auto;padding:20px 18px 96px}
.home .scr{padding-bottom:90px}
.top{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px}
.pro{background:var(--ink);color:#fff;font-size:12px;font-weight:700;padding:5px 10px;border-radius:999px}
.tap{cursor:pointer}
.proc{height:100%;overflow:hidden;padding:20px 20px 0}
.proc .top{margin-bottom:10px}
.ptok{display:flex;align-items:center;gap:10px;height:44px;font-size:15px;color:var(--mute);font-weight:600;white-space:nowrap;overflow:hidden}
.ptok .ti{width:36px;height:36px;border-radius:6px;background:#fff;border:1px solid var(--hair);display:grid;place-items:center;color:var(--ink);flex:none;font-size:16px}
.ptok b{color:var(--ink);font-size:16px}
.pline{display:flex;align-items:center;gap:10px;margin:14px 0 14px;min-height:40px}
.pline h2{margin:0;font-size:30px;line-height:1.12;letter-spacing:-.025em;font-weight:800}
.pdone{width:32px;height:32px;border-radius:50%;background:var(--tealx);color:#fff;display:grid;place-items:center;flex:none;opacity:0;transform:scale(.6);font-weight:800}
.go2 .pdone{animation:settle .22s cubic-bezier(.2,.9,.3,1) 1780ms both}
.pbar{display:grid;grid-template-columns:repeat(3,1fr);gap:5px;height:12px}
.pbar span{background:var(--track);border-radius:3px;overflow:hidden}
.pbar i{display:block;height:100%;background:var(--tealx);transform:scaleX(0);transform-origin:0 50%}
.go2 .pbar i{animation:fill .48s cubic-bezier(.45,0,.25,1) var(--d) both}
.plab{display:grid;grid-template-columns:repeat(3,1fr);gap:5px;margin:10px 0 0;padding:0;list-style:none}
.plab li{display:flex;flex-direction:column;gap:5px;min-width:0}
.plab .dot{position:relative;width:18px;height:18px;border-radius:50%;border:2px solid #D6CDC5}
.plab .dot i{position:absolute;inset:-2px;border-radius:50%;opacity:0}
.plab .dot .rg{border:2px solid var(--tealx)}
.plab .dot .ok{background:var(--tealx);display:grid;place-items:center;transform:scale(.5);color:#fff;font-size:10px;font-weight:800;font-style:normal}
.go2 .plab .rg{animation:on 1ms linear var(--d) both}
.go2 .plab .ok{animation:settle .16s var(--out) var(--e) both}
.plab .t{font-size:14px;line-height:1.25;font-weight:700;color:var(--soft)}
.go2 .plab .t{animation:ink 1ms linear var(--d) both}
.pmat{position:relative;margin-top:14px;background:#fff;border:1px solid var(--hair);border-radius:8px;padding:10px;overflow:hidden}
.pscan{position:absolute;left:0;right:0;top:0;height:2px;background:var(--tealx);box-shadow:0 0 10px 2px rgba(11,123,127,.35);opacity:0;z-index:4}
.go2 .pscan{animation:scan 1.55s cubic-bezier(.4,0,.2,1) 150ms both}
.ing{display:grid;grid-template-columns:36px 1fr 24px;gap:10px;align-items:center;padding:8px 0;border-top:1px solid var(--hair);opacity:.4;filter:grayscale(1)}
.ing:first-child{border-top:0}
.go2 .ing{animation:read .2s linear var(--d) both}
.ing .oi{width:36px;height:36px;border-radius:6px;background:var(--tsoft);color:var(--tealx);display:grid;place-items:center;font-weight:800}
.ing small{display:block;font-size:12.5px;color:var(--mute);font-weight:600}
.ing b{display:block;font-size:16px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ing .ck{width:22px;height:22px;border-radius:50%;background:var(--tealx);color:#fff;display:grid;place-items:center;opacity:0;transform:scale(.5);font-size:12px;font-weight:800}
.go2 .ing .ck{animation:settle .16s var(--out) var(--e) both}
.pdraft{margin-top:12px;background:#fff;border:1px solid var(--hair);border-radius:8px;padding:10px 12px;display:grid;gap:10px}
.pdraft small{display:block;font-size:11px;font-weight:800;letter-spacing:.06em;color:var(--mute)}
.pdraft .dh b{font-size:16px;font-weight:800}.pdraft .cur{display:inline-block;width:2px;height:16px;background:var(--tealx);vertical-align:-2px;margin-left:1px;animation:blink .8s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
.pdraft .sk i{display:block;height:8px;border-radius:4px;background:var(--track);margin-top:6px;transform-origin:0 50%;transform:scaleX(0)}
.go2 .pdraft .sk i{animation:fill .5s cubic-bezier(.45,0,.25,1) var(--d) both}
.go2 .pdone{animation-delay:2700ms!important}
.toast{position:absolute;left:16px;right:16px;bottom:86px;justify-content:center;text-align:center;z-index:60;background:var(--ink);color:#fff;border-radius:12px;padding:11px 16px;font-size:14px;font-weight:650;display:none;gap:8px;align-items:center;box-shadow:var(--sh-2);pointer-events:none}
.toast.on{display:flex;animation:rise .3s var(--ease) both}
.rv{animation:rv .3s var(--out) var(--d,0ms) both}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important}}
@media (max-width:520px){
 body{padding:0}
 .wrap{gap:0}
 .side{order:2;padding:18px 16px 28px;max-width:none}
 .phone{width:100%;height:100dvh;border:0;border-radius:0}
}
/* home */
''' + scope(home_css, '.home') + '\n/* output */\n' + scope(css_out, '.out') + r'''
.out .scr{overflow-y:auto;overflow-x:hidden}
.scr,.sbody{overscroll-behavior:contain}
.dim{touch-action:none}
.scr.flock{overflow:hidden;touch-action:none}
.tr{display:flex;align-items:center;gap:10px}.acct{font-size:13px;font-weight:700;color:var(--mute);cursor:pointer}
.ptag,.stag{display:inline-block;font-size:10px;font-weight:800;letter-spacing:.04em;text-transform:uppercase;color:var(--soft);border:1px solid var(--line);border-radius:6px;padding:1px 5px;margin-left:6px;vertical-align:middle;font-style:normal}
.stag{color:var(--tealx);border-color:var(--tealb)}
.meta{display:flex;flex-wrap:wrap;align-items:center;gap:4px}
.out .idea,.out .meta,#hooks .from{display:none}
#v-out #hooks{display:none}
#v-out.lv .top,#v-out.lv #osrc,#v-out.lv #oscr>h1,#v-out.lv #oing,#v-out.lv #oscr>.ostart,#v-out.lv #ofrom,#v-out.lv #obar{display:none!important}
#v-out.lv #oscr{padding-top:0}
#v-out .bk .lv-ing{border-top:1px solid #b9dcdc;margin-top:12px;padding-top:10px}#v-out .bk .lv-ing small{display:block;font-size:11.5px;font-weight:800;letter-spacing:.5px;color:var(--teal);text-transform:uppercase;margin-bottom:6px}#v-out .bk .lv-ing div{display:flex;flex-wrap:wrap;gap:6px}#v-out .bk .lv-ing span{background:#fff;border-radius:7px;padding:4px 8px;font-size:12.5px;font-weight:600}
#v-out .bk .lv-start{display:flex;align-items:center;gap:10px;margin:6px 0}#v-out .bk .lv-start::before,#v-out .bk .lv-start::after{content:'';flex:1;height:2px;background:var(--ink)}#v-out .bk .lv-start span{font-size:12.5px;font-weight:800}
.oing{background:#EDE6E0;border-radius:14px;padding:14px;margin:0 0 4px}.oing .oh{font-size:11.5px;font-weight:800;letter-spacing:.5px;color:var(--mute);text-transform:uppercase;margin-bottom:8px}.oing .oc{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:12px}.oing .oc span{background:#fff;border-radius:7px;padding:4px 8px;font-size:12.5px;font-weight:600}.oing .oi{border-top:1px solid #DCD3CC;padding-top:10px}.oing .oi p{font-size:15px;font-weight:700;line-height:1.35;margin-top:4px}.ostart{display:flex;align-items:center;gap:10px;margin:18px 0 14px}.ostart::before,.ostart::after{content:'';flex:1;height:2px;background:var(--ink)}.ostart span{font-size:12.5px;font-weight:800}
.ownx{display:none;margin-top:8px}
.srcl{font-size:12.5px;font-weight:600;color:var(--mute);margin:6px 0 2px}
/* spacing pass 25 Nov (Veejay): more air on the script page */
#v-out .srcl{margin:12px 0 6px}
#v-out h1{margin:0 0 20px}
#v-out #hooks .hg{padding:16px 16px 14px;margin:0 0 16px}
#v-out #hooks .gh{margin:0 0 12px}
#v-out #hooks .ho{padding:12px 14px;margin:0 0 10px}
#v-out #hooks .ho:last-child{margin-bottom:0}
#v-out .tele{margin:8px 0 8px}
#v-out .sech{margin:28px 2px 12px}
#v-out #obody .blk,#v-out #obody .verdict{margin-bottom:14px}
#v-out #obody .hook{margin-bottom:16px;position:relative;padding-right:44px}#obody .hook .hpen{position:absolute;top:10px;right:10px;width:30px;height:30px;border-radius:8px;display:grid;place-items:center;cursor:pointer;color:inherit;opacity:.85}#obody .hook .hpen:hover{background:rgba(255,255,255,.14)}.chm{position:absolute;inset:0;background:rgba(23,19,18,.45);z-index:50;display:flex;align-items:center;justify-content:center;padding:18px;animation:fade .2s both}.chm .in{background:#F4F0EC;border-radius:16px;padding:18px;width:100%;box-shadow:0 10px 30px rgba(23,19,18,.2)}.chm h3{font-size:19px;font-weight:800;margin-bottom:4px}.chm .sub{font-size:12.5px;color:var(--mute);line-height:1.4;margin-bottom:12px}.chm .op{display:flex;gap:10px;align-items:center;background:#fff;border:1.5px solid var(--line);border-left:4px solid var(--c,#999);border-radius:11px;padding:10px 12px;margin-bottom:8px;cursor:pointer}.chm .op.on{border-color:var(--tealx);border-left-color:var(--tealx);background:#E1F1F2}.chm .op small{display:block;font-size:10.5px;font-weight:800;letter-spacing:.5px;color:var(--c,#999)}.chm .op b{font-size:14px;line-height:1.3}.chm .op .rd{margin-left:auto;flex:none;width:16px;height:16px;border-radius:50%;border:2px solid var(--line)}.chm .op.on .rd{border:5px solid var(--tealx)}.chm .go2{width:100%;margin-top:6px;background:var(--red,#D92D48);color:#fff;border:0;border-radius:11px;padding:12px;font-size:14.5px;font-weight:700;cursor:pointer}.chm .go2.off{opacity:.45;cursor:default}
.idea{display:flex;align-items:center;gap:8px;margin:4px 0 2px}.idea small{font-size:11px;font-weight:800;letter-spacing:.06em;color:var(--mute)}.idea b{font-size:12px;font-weight:800;background:var(--ink);color:#fff;border-radius:6px;padding:1px 6px}
.from2{font-size:13px;color:var(--mute);margin:6px 0}.from2 b{color:var(--ink)}
.sech{display:flex;align-items:baseline;gap:8px;margin:16px 2px 6px}.sech b{font-size:12px;font-weight:800;letter-spacing:.06em}.sech em{font-style:normal;font-size:12px;font-weight:700;color:var(--mute)}
.beat{display:flex;align-items:baseline;gap:6px;font-size:12px;font-weight:700;color:var(--mute);margin:0 0 4px}.beat b{color:var(--ink);font-size:12.5px}.beat span{color:var(--ink);text-transform:lowercase}.beat em{font-style:normal;margin-left:auto}
.cols+.cols .beat,.beatw{margin-top:6px}
.tele{cursor:pointer}
.rew{text-align:center;margin:22px 0 8px}.rew b{display:block;font-size:15px;margin-bottom:8px}.rew small{display:block;font-size:12px;color:var(--mute);margin-top:6px}.rew .btn{display:block}
.rew .btn.off{opacity:.45;pointer-events:none}
.obar3{display:flex;gap:8px;width:100%}.obar3 .btn{flex:1}
.cpm{position:absolute;right:16px;bottom:84px;background:#fff;border:1px solid var(--line);border-radius:12px;box-shadow:var(--sh-2);z-index:30;overflow:hidden;animation:rise .25s var(--ease) both}
.cpm div{padding:11px 16px;font-size:14px;font-weight:700;cursor:pointer}.cpm div+div{border-top:1px solid var(--hair)}
.tp{position:absolute;inset:0;background:#141110;color:#fff;z-index:40;display:flex;flex-direction:column;animation:fade .25s both}
.tp .tph{display:flex;justify-content:space-between;align-items:center;padding:18px 18px 8px}
.tp .tph span{font-size:13px;font-weight:800;cursor:pointer;background:rgba(255,255,255,.12);border-radius:999px;padding:6px 12px}
.tp .tpb{flex:1;overflow-y:auto;padding:30vh 24px 50vh;scroll-behavior:auto}
.tp .tpb p{font-size:26px;line-height:1.35;font-weight:800;margin:0 0 22px}
.multi3 .chip.off{opacity:.45}
.phone{overscroll-behavior:contain}
.out .blk{cursor:pointer}
.out .ho{cursor:pointer}
.out .gh span{cursor:pointer}
.out .menu div{cursor:pointer}
.out .menu div.picked{background:var(--tealx)}
.out .mi .add{cursor:pointer}
.out .btn{cursor:pointer}
.out .back{cursor:pointer}
.out .hooks{margin-bottom:4px}
.out .hk-toggle{font-size:12.5px;font-weight:800;color:var(--tealx);margin:0 2px 10px;cursor:pointer}
.out .menu{animation:unroll .34s var(--snap) both}
.out .blk,.out .btn,.out .ho,.out .gh span,.out .back{transition:transform .15s var(--ease),background .2s,box-shadow .2s,border-color .2s}
.out .btn:active,.out .ho:active,.out .back:active{transform:scale(.98)}
.out .blk:active{transform:scale(.99)}
.out .ho.sw{animation:rv .3s var(--out) var(--d,0ms) both}
__LIVECSS__
/* writing screen = the live loading bowl (mixer), rules copied as is from the live CSS */
__BOWLCSS__
#v-writing .proc{display:flex;flex-direction:column;--coral:#ff4f5e;--coral-d:#d8304a;--teal:#0b7b7f;--teal-soft:#e4f4f4;--ink:#171312;--mid:#766c67;--hair:#e4dcd5;--pill:#eae3dd}
#v-writing .wcol{display:flex;flex-direction:column;gap:16px;width:100%;max-width:520px;margin:0 auto}
#v-writing .wh{margin:4px 0 0;font-size:28px;line-height:1.12;letter-spacing:-.025em;font-weight:800}
#v-writing .sc-bowl{height:250px}
/* 30 Nov call: each section gets its own color, like the hook */
#v-out .bk .sc-bodyc{box-shadow:inset 5px 0 0 #3B6FB6;background:linear-gradient(#f3f7fc,#fff 60%);border-color:#cddcee}#v-out .bk .sc-bodyc>.sc-ph b{color:#3B6FB6}
#v-out .bk .sc-ctac{box-shadow:inset 5px 0 0 #B4531F;background:linear-gradient(#fcf5f1,#fff 60%);border-color:#efd8ca}#v-out .bk .sc-ctac .sc-ph b{color:#B4531F}
#v-out .bk .sc-bodyc .sc-step{background:transparent}
#v-out .bk .sc-bodyc .sc-step .sc-sp b,#v-out .bk .sc-bodyc .sc-step .sn{color:#3B6FB6}#v-out .bk .sc-bodyc .sc-step .sn{background:#e6eef8}
#v-out .bk .sc-sfq p{margin:6px 0;font-size:15px;font-weight:600;line-height:1.4}#v-out .bk .sc-sfq p b{font-weight:800;margin-right:4px;color:#3B6FB6}
/* 1 Dec Ivan: script looked skinny on phone, wider cards */
#v-out #oscr{padding-left:0;padding-right:0}
#v-out .bk .sc-pad{padding-left:12px;padding-right:12px}
#v-out .bk .sc-hookc{padding:16px 16px 18px 18px}
#v-out .bk .sc-ctac{padding:16px 16px 18px 18px}
#v-out .bk .sc-bodyc>.sc-ph{padding:14px 16px 0 18px}#v-out .bk .sc-bodyc>.sc-dir{padding:4px 16px 14px 18px}
#v-out .bk .sc-step{padding:12px 16px 16px 18px}
#v-out .bk .sc-sp .sn{width:28px;height:28px;font-size:13.5px}
/* home: live sections below Searched by creators like you */
.livehd{margin:26px 0 4px;font-size:12px;font-weight:750;letter-spacing:.06em;text-transform:uppercase;color:var(--mute)}
.lvlast{display:flex;align-items:center;gap:12px;background:#fff;border:1px solid var(--line,#e4dcd5);border-radius:14px;padding:12px 14px;margin-top:8px;font-size:14px;font-weight:650}
.lvlast small{display:block;font-size:11.5px;font-weight:500;color:var(--mute)}.lvlast b{color:#d8304a}
.lvdot{width:10px;height:10px;border-radius:50%;background:#ff4f5e;box-shadow:0 0 0 5px #ffe3e5;flex:none}
.lvtt{background:#fff;border:1px solid var(--line,#e4dcd5);border-radius:14px;padding:14px;display:flex;flex-direction:column;gap:4px}
.lvtt small{color:var(--mute);font-size:13px}.lvbtn{align-self:flex-start;margin-top:8px;background:var(--ink,#171312);color:#fff;border-radius:10px;padding:8px 12px;font-size:13px;font-weight:700}
#v-out .bk .lv-undo{display:flex;align-items:center;gap:8px;background:var(--ink);color:#fff;border-radius:12px;padding:10px 14px;font-size:13.5px;font-weight:700;margin:12px 0 4px}
#v-out .bk .lv-undo button{margin-left:auto;background:none;border:0;color:#fff;text-decoration:underline;font:inherit;cursor:pointer}

/* ---------- DESKTOP (30 Nov call). Toggle Phone / Desktop in the notes, or ?view=desktop. Pattern from the live desktop: white left nav, centered content, sheets become centered pop-ups ---------- */
.vmode{margin:0 0 14px}.vmode button{font-size:13px;padding:6px 12px}
.dside{display:none}
body.desk .phone{width:min(1100px,calc(100vw - 400px));min-width:900px;height:min(820px,calc(100dvh - 48px));border-radius:16px;border-width:8px}
body.desk .dside{display:flex;flex-direction:column;gap:2px;position:absolute;left:0;top:0;bottom:0;width:220px;background:#fff;border-right:1px solid var(--hair);padding:18px 12px;z-index:6}
.dside .logo{font-weight:800;font-size:18px;padding:0 12px;height:40px;display:flex;align-items:center;margin-bottom:14px}.dside .logo b{color:#1FB2C2;font-weight:800}
.dside-nav{display:flex;flex-direction:column;gap:2px}
.dside-nav span{display:flex;align-items:center;gap:12px;height:42px;padding:0 12px;border-radius:8px;font-size:14.5px;font-weight:600;cursor:pointer;color:var(--ink)}
.dside-nav span:hover{background:var(--bg)}.dside-nav span.on{background:#EAE3DD;font-weight:700}
.dside-nav svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linejoin:round;stroke-linecap:round;flex:none}
.dsp{flex:1}
.dside-up{background:#d8304a;color:#fff;border-radius:10px;height:40px;display:flex;align-items:center;justify-content:center;font-size:14px;font-weight:700;margin:0 4px 10px}
.dside-acct{display:flex;align-items:center;gap:12px;height:44px;padding:0 12px;font-size:14.5px;font-weight:600}
.dside-av{width:30px;height:30px;border-radius:50%;background:#d8304a;color:#fff;display:grid;place-items:center;font-size:13px;font-weight:800}
body.desk .view{left:220px}
body.desk .nav.tabnav,body.desk .top .tr,body.desk .top:not(:has(.x,.back)){display:none!important}
body.desk .scr{padding:36px max(40px,calc((100% - 880px)/2)) 48px}
body.desk .toast{left:auto;right:24px;bottom:24px;width:380px}
/* home: the two cards side by side, the three lists in a row */
body.desk #v-home .scr{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));column-gap:20px;align-content:start;align-items:start}
body.desk #v-home .scr>*{grid-column:1/-1}
body.desk #v-home #fcard,body.desk #v-home #wcard{grid-column:span 3;margin-bottom:0}
body.desk #v-home .sec2{grid-column:span 3;margin-top:32px}
body.desk #v-home .sec2:last-child{grid-column:1/-1}
body textarea{font-family:inherit}
body.desk .side{max-height:calc(100dvh - 48px);overflow-y:auto;padding-right:6px}
body.desk #v-home h1{font-size:36px;margin-bottom:24px}
body.desk #v-home .hi{margin-top:0}
body.desk #v-home .th{height:150px}
/* Script tab: one big idea box, centered */
body.desk #v-script .scr{padding-left:max(40px,calc((100% - 680px)/2));padding-right:max(40px,calc((100% - 680px)/2));padding-top:88px}
body.desk #v-script h1{font-size:36px!important;margin-top:0!important}
body.desk #v-script .card{padding:28px}
body.desk #v-script .sbar textarea{font-size:19px;min-height:110px}
/* questions: centered pop-up instead of a bottom sheet */
body.desk .home .sheet{top:50%;left:50%;right:auto;bottom:auto;width:600px;height:min(700px,calc(100% - 48px));transform:translate(-50%,-50%);border-radius:20px;padding:18px 24px 0;animation:fade .2s both}
body.desk .home .sheet.closing{animation:fadeout .2s both}
body.desk .home .sheet .grab{display:none}
/* writing screen */
body.desk #v-writing .proc{padding:24px 40px}
body.desk #v-writing .wcol{margin-top:24px}
/* search + not-changing screens */
body.desk #v-srch .scr,body.desk #v-same .scr{padding-left:max(40px,calc((100% - 640px)/2));padding-right:max(40px,calc((100% - 640px)/2))}
/* script page: centered column, Save / Share / Copy under IDEA */
body.desk #v-out .scr{padding:24px 0 48px}
body.desk #v-out .bk .dpage{max-width:720px;margin:0 auto}
body.desk #v-out .bk .sc-pad{padding:16px 24px 40px}
body.desk #v-out .bk .sc-pad{padding-left:24px;padding-right:24px}
body.desk #v-out .bk .sc-act{position:static;padding:0;background:none;border:0}
body.desk #v-out .bk .sc-tb2{padding-left:24px}
/* Change the hook + Edit sheets: centered pop-ups */
body.desk #v-out .bk.lvs .hm-sheet{top:50%;left:50%;right:auto;bottom:auto;width:560px;max-height:calc(100% - 48px);transform:translate(-50%,-50%);border-radius:20px;padding:20px 24px 24px;animation:fade .2s both}
body.desk #v-out .bk.lvs .hm-sheet .grab{display:none}
body.desk #v-out .bk.lvs .sc-sheet .sc-hk{max-height:none}
</style></head><body>
<div class="wrap">
<div class="phone">
<nav class="dside"><div class="logo">UGC<b>Breakouts</b></div><div class="dside-nav tabnav" id="dnav"><span data-t="home" class="on"><svg viewBox="0 0 24 24"><path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg>Home</span><span data-t="top"><svg viewBox="0 0 24 24"><path d="M12 3c1 4 6 6 6 11a6 6 0 0 1-12 0c0-3 2-5 3-6 0 2 1 3 2 3 0-3 0-5 1-8z"/></svg>Breakouts</span><span data-t="script"><svg viewBox="0 0 24 24"><path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M14 6l4 4"/></svg>Script</span><span data-t="lib"><svg viewBox="0 0 24 24"><path d="M6 3h12v18l-6-4-6 4z"/></svg>Library</span></div><div class="dsp"></div><div class="dside-up">Pro</div><div class="dside-acct"><span class="dside-av">V</span>Account</div></nav>

<!-- HOME (v5) -->
<div class="view home on" id="v-home"><div class="scr">
 <div class="top"><div class="logo">UGC<b>Breakouts</b></div><div class="tr"><div class="pro">Pro</div><span class="acct">Account</span></div></div>
 <div class="hi">Hi Veejay</div><h1>What are you filming next?</h1>
 <div class="card p" id="fcard"><div class="fhead"><div class="ct">Breakout Finder</div><div class="x" id="fclose" style="display:none">Close</div></div><div class="cs" id="fcs">High views from small accounts, in your niche</div>
  <div class="box" id="fbox"><input id="fq" placeholder="Search a product or #hashtag" autocomplete="off"><div class="go r" id="fgo">→</div></div>
  <div id="fdef"><div class="sml s" style="margin-top:14px">Suggested products</div><div class="chips srch" style="margin-top:8px"><div class="chip">Lip oil</div><div class="chip">Moisturizer</div><div class="chip">Pilates</div><div class="chip">Crocs</div><div class="chip">Owala</div><div class="chip">Rhode beauty</div><div class="chip">Nike</div></div></div>
  <div id="fopen" style="display:none"><div class="sug" id="fsug" style="display:none"></div>
   <div id="fpop"></div></div></div>
 <div class="card t" id="wcard"><div class="fhead"><div class="ct">Write a script</div><div class="x" id="wclose" style="display:none">Close</div></div><div class="cs" id="wcs">Built from your profile</div>
  <div class="box" id="pbox"><input id="prod" placeholder="What's the product?" autocomplete="off"><div class="go g" id="pgo">→</div></div>
  <div class="sml s" style="margin-top:14px">Suggested products</div><div class="chips" style="margin-top:8px" id="pchips"><div class="chip tap">Lip oil</div><div class="chip tap">Moisturizer</div><div class="chip tap">Pilates</div><div class="chip tap">Crocs</div><div class="chip tap">Owala</div><div class="chip tap">Rhode beauty</div><div class="chip tap">Nike</div></div>
  <div class="bbrief" id="bbrief"><span class="bi">PDF</span><span><b>Start from a brand brief</b><small>Paste it or upload a PDF</small></span><span class="chev">›</span></div></div>
 <div class="sec2"><div class="sh"><h2>What creators are searching</h2><span>this week</span></div>
  <div class="list srchl">
   <div class="li"><div class="n">1</div><div class="lt">lip liner<div class="lm">214 searches</div></div><div class="up">▲ 38%</div></div>
   <div class="li"><div class="n">2</div><div class="lt">get ready with me<div class="lm">171 searches</div></div><div class="up">▲ 12%</div></div>
   <div class="li"><div class="n">3</div><div class="lt">self tanner<div class="lm">96 searches</div></div><div class="up">new</div></div>
   <div class="li"><div class="n">4</div><div class="lt">fridge restock<div class="lm">88 searches</div></div><div class="up">▲ 20%</div></div>
   <div class="li"><div class="n">5</div><div class="lt">heatless curls<div class="lm">61 searches</div></div><div class="up">▲ 5%</div></div>
  </div></div>
 <div class="sec2"><div class="sh"><h2>Searched by creators like you</h2></div>
  <div class="chips srch" style="margin-top:0"><div class="chip">Lip oil</div><div class="chip">Concealer</div><div class="chip">Water bottle</div><div class="chip">Mini fridge</div><div class="chip">Day in my life</div></div>
  <div class="hnote">"Like you" = same niche and a similar follower count. Each chip starts a search.</div></div>
 <div class="livehd">Same as live, not changing</div>
 <div class="lvlast"><span class="lvdot"></span><span><small>Your last search was &lsquo;sunscreen&rsquo;</small>Try <b>Collagen powder</b> next</span></div>
 <div class="sec2"><div class="sh"><h2>New Breakouts this week</h2></div>
  <div class="list"><div class="li"><div class="lt">&ldquo;Or play both sides and find a hybrid option&hellip;&rdquo;<div class="lm">sunscreen &middot; 1.4M views &middot; 50x usual</div></div></div>
  <div class="li"><div class="lt">&ldquo;Eyes is burning, but that Youth Extending Fluid EATS.&rdquo;<div class="lm">sunscreen &middot; 261K views &middot; 287x usual</div></div></div></div></div>
 <div class="sec2"><div class="sh"><h2>Your TikTok</h2></div>
  <div class="lvtt"><b>No TikTok connected</b><small>Connect it and we&rsquo;ll find your breakouts. Searches work now.</small><span class="lvbtn">Connect TikTok</span></div></div>
 <div class="sec2"><div class="sh"><h2>Recent searches</h2><span>See all</span></div>
  <div class="list"><div class="li"><div class="lt">sunscreen<div class="lm">632 breakouts &middot; all open</div></div></div><div class="li"><div class="lt">body lotion<div class="lm">66 breakouts &middot; all open</div></div></div><div class="li"><div class="lt">perfume<div class="lm">256 breakouts &middot; all open</div></div></div></div></div>
 <div class="sec2"><div class="sh"><h2>Recent analyses</h2><span>See all</span></div>
  <div class="list"><div class="li"><div class="lt">&ldquo;I love a warm toned brown lip liner&rdquo;<div class="lm">62x usual</div></div></div><div class="li"><div class="lt">&ldquo;Perfect everyday lip balm&rdquo;<div class="lm">241x usual</div></div></div></div></div>
 <div class="sec2"><div class="sh"><h2>Recent scripts</h2><span>See all</span></div>
  <div class="list"><div class="li"><div class="lt">&ldquo;Left side is dry, right side gets my favorite moisturizer.&rdquo;<div class="lm">moisturizer &middot; 0:30 &middot; 4 parts</div></div></div><div class="li"><div class="lt">&ldquo;I put sunscreen on half my arm. Guess which half?&rdquo;<div class="lm">sunscreen &middot; 0:30 &middot; 4 parts</div></div></div></div></div>
</div>
<div class="dim" id="fdim" style="display:none"></div>
<div class="dim" id="wdim" style="display:none"></div>
<div class="nav tabnav" id="hnav"><span data-t="home" class="on">Home</span><span data-t="top">Breakouts</span><span data-t="script">Script</span><span data-t="lib">Library</span></div>
<div class="dim" id="dim" style="display:none"></div>
<div class="sheet" id="sheet" style="display:none">
 <div class="grab"></div>
 <div class="shead"><h1><span id="stitle">Lip oil</span> script <span style="font-size:15px;color:var(--mute);font-weight:600">✎</span></h1><div class="x" id="sclose">Close</div></div>
 <div class="sbody">
  <div class="bblock" id="bblock" style="display:none"><div class="qt">Brand brief</div>
   <textarea class="tx" id="btext" rows="3" placeholder="Paste the brand&rsquo;s brief"></textarea>
   <label class="bup">Upload a PDF<input type="file" id="bpdf" accept=".pdf,application/pdf"></label>
   <div class="bfile" id="bfile"><span id="bfname">brief.pdf</span><span class="rm" id="brm">Remove</span></div></div>
  <div class="q2"><div class="qt">How long?</div><div class="chips one" data-q="len"><div class="chip tap">15s</div><div class="chip tap">30s</div><div class="chip tap on">45s</div><div class="chip tap">60s</div><div class="chip tap">90s</div><div class="chip tap">120s+</div></div></div>
  <div class="q2"><div class="qt">How will you film it?</div><div class="chips one" data-q="film"><div class="chip tap on">Surprise me</div><div class="chip tap">Talking to camera</div><div class="chip tap">Voiceover + b-roll</div><div class="chip tap">Text on screen</div><div class="chip tap">Hands only</div><div class="chip tap">Day in my life</div><div class="chip tap">Get ready with me</div><div class="chip tap">Green screen</div><div class="chip tap">Skit</div><div class="chip tap">Street interview</div><div class="chip tap">Car talk</div><div class="chip tap own">+ Add your own</div></div><input class="tx ownx" maxlength="60" placeholder="How will you film it?"></div>
  <div class="q2"><div class="qt">What tone?</div><div class="chips one" data-q="tone"><div class="chip tap on">Surprise me</div><div class="chip tap">Funny</div><div class="chip tap">Calm and real</div><div class="chip tap">Hype</div><div class="chip tap">Story</div><div class="chip tap">Bestie chat</div><div class="chip tap">Teacher</div><div class="chip tap">Shocked</div><div class="chip tap">Honest review</div><div class="chip tap">Cozy</div><div class="chip tap">Dramatic</div><div class="chip tap own">+ Add your own</div></div><input class="tx ownx" maxlength="60" placeholder="Describe the tone"></div>
  <div class="more" id="more"><span>Add more detail<i style="font-style:normal;font-weight:600;color:var(--mute);font-size:12.5px;margin-left:6px">optional</i></span><span id="moreic">+</span></div>
  <div id="detail" style="display:none">
   <div class="q2"><div class="qt">What should the video do?</div><div class="chips one" data-q="do"><div class="chip tap">Sell it</div><div class="chip tap">Review it</div><div class="chip tap">How to use it</div><div class="chip tap">Before and after</div><div class="chip tap">Unboxing</div><div class="chip tap">Compare it</div><div class="chip tap own">+ Add your own</div></div><input class="tx ownx" maxlength="60" placeholder="What should it do?"></div>
   <div class="q2"><div class="qt">Hook that works</div><input class="tx" id="dhookin" placeholder="Paste a hook you know works"></div>
   <div class="q2"><div class="qt">Problem it solves</div><input class="tx" placeholder="What problem does it fix?"></div>
   <div class="q2"><div class="qt">Solution it gives</div><input class="tx" placeholder="How does it fix it?"></div>
   <div class="q2"><div class="qt">Must say</div><input class="tx" placeholder="Anything the video has to say"></div>
   <div class="q2"><div class="qt">Avoid saying</div><input class="tx" placeholder="Anything to leave out"></div>
   <div class="q2"><div class="qt">CTA</div><div class="chips one opt" data-q="cta"><div class="chip tap">Link in bio</div><div class="chip tap">Tap the orange cart</div><div class="chip tap">Comment for link</div><div class="chip tap">Follow for more</div><div class="chip tap own">+ Add your own</div></div><input class="tx ownx" maxlength="60" placeholder="Your CTA"></div>
  </div>
 </div>
 <div class="scta"><div class="btn o" id="skip">Skip</div><div class="btn g" style="flex:2" id="write">Write my script</div></div>
</div>
</div>

<!-- SEARCH PROCESSING (Ivan 6:18 AM: more entertaining) -->
<div class="view home" id="v-srch"><div class="scr">
 <div class="top"><div class="x" id="qback">← Home</div><div class="tr"><div class="pro">Pro</div><span class="acct">Account</span></div></div>
 <div class="qrow"><span>Searching</span><b id="qterm">lip oil</b><span class="qel" id="qel">0:00</span></div>
 <h2 class="qh" id="qh">Finding your Viral Breakouts</h2>
 <ol class="qsteps" id="qsteps"><li><span class="d">✓</span>Finding your Viral Breakouts</li><li><span class="d">✓</span>Calculating Breakout Score</li><li><span class="d">✓</span>Building strategy</li></ol>
 <div class="qstats"><div><b id="qn">0</b><small>videos checked</small></div><div><b id="qk">0</b><small>breakouts found</small></div></div>
 <div class="qfeedw"><div class="qscan"></div><div class="qfeed" id="qfeed"></div></div>
 <div class="qdone" id="qdone"><h3>Breakouts ready</h3><div class="btn g" id="qsee">See breakouts</div></div>
 <div class="hnote">Usually ~1-2 mins. Shortened in this mock.</div>
</div><div class="nav tabnav"><span data-t="home">Home</span><span data-t="top" class="on">Breakouts</span><span data-t="script">Script</span><span data-t="lib">Library</span></div></div>

<!-- SCREENS WE ARE NOT CHANGING (Ivan 6:18 AM) -->
<div class="view home" id="v-same"><div class="scr">
 <div class="top"><div class="x" id="sback">← Back</div><div class="tr"><div class="pro">Pro</div><span class="acct">Account</span></div></div>
 <h1 id="sametitle">Breakouts for "lip oil"</h1>
 <div class="same"><b>Same as live, not changing</b><span>This screen stays exactly as it is in the app today. Only Home, the Breakout Finder, Write a script and the script page change in this round.</span></div>
</div><div class="nav tabnav" id="samenav"><span data-t="home">Home</span><span data-t="top" class="on">Breakouts</span><span data-t="script">Script</span><span data-t="lib">Library</span></div></div>

<!-- SCRIPT TAB (30 Nov call): one big idea bar with Brief Buddy inside it, no search -->
<div class="view home" id="v-script"><div class="scr">
 <div class="top"><div class="logo">UGC<b>Breakouts</b></div><div class="tr"><div class="pro">Pro</div><span class="acct">Account</span></div></div>
 <h1 style="margin-top:14px">Write a script</h1>
 <div class="card t"><div class="ct">Start with your idea</div><div class="cs">A product or a video idea. Built from your profile.</div>
  <div class="sbar"><textarea id="sidea" rows="3" placeholder="What's the product or idea?"></textarea>
   <div class="sbrow"><div class="bbud" id="sbud"><span class="bi">PDF</span><span>Brief Buddy<small>Paste or upload a brand brief</small></span></div><div class="go g" id="sgo">&rarr;</div></div></div>
  <div class="sml s" style="margin-top:14px">Suggested products</div><div class="chips" style="margin-top:8px" id="schips"><div class="chip tap">Lip oil</div><div class="chip tap">Moisturizer</div><div class="chip tap">Pilates</div><div class="chip tap">Crocs</div><div class="chip tap">Owala</div><div class="chip tap">Rhode beauty</div><div class="chip tap">Nike</div></div></div>
</div><div class="nav tabnav"><span data-t="home">Home</span><span data-t="top">Breakouts</span><span data-t="script" class="on">Script</span><span data-t="lib">Library</span></div></div>

<!-- WRITING -->
<div class="view" id="v-writing"><div class="proc bk" id="proc"><div class="top"><div class="logo" style="font-weight:800;font-size:17px">UGC<b style="color:#1FB2C2">Breakouts</b></div><div class="tr"><div class="pro">Pro</div><span class="acct">Account</span></div></div><div class="wcol"><div class="ptok"><span class="ti">✎</span><b id="wprod">Lip oil</b> · <span id="wsub">your own idea</span></div><h2 class="wh" id="wtitle">Writing your script</h2><div class="sc-bowl" id="wbowl"><div class="pile" id="wpile"></div><div class="dish"></div></div><div class="sc-pb"><i id="wpb" style="width:0%"></i></div><ol class="sc-gl" id="wgl"></ol></div></div></div>

<!-- OUTPUT -->
<div class="view out" id="v-out"><div class="scr" id="oscr">
 <div class="top"><div class="back" id="oback">← Home</div><div class="tr"><div class="pro">Pro</div><span class="acct">Account</span></div></div>
 <div class="idea"><small>IDEA</small><b id="oidea">30s</b></div>
 <div class="srcl" id="osrc">From your idea</div>
 <h1>Lip oil script <span>✎</span></h1>
 <div class="meta"><div class="tag lay" id="otag"></div><span class="ptag">Proposal</span><div class="tag len" id="olen"></div><span class="stag">Sample script</span></div>
 <div class="from2" id="ofrom" style="display:none"></div>
 <div class="oing" id="oing"></div>
 <div class="ostart"><span>Your script starts here</span></div>
 <div class="hooks" id="hooks">__HOOKS__</div>
 <div id="obody"></div>
</div><div class="bar" id="obar"></div></div>

<div class="toast" id="toast"></div>
</div>

<div class="side">
 <h3>Script Writer flow (clickable)</h3>
 <div class="lays vmode" id="vmode"><button class="on" data-m="phone">Phone</button><button data-m="desk">Desktop</button></div>
 <div class="lbl" style="margin-top:4px">What changed for Lester (1 Dec)</div>
 <ol class="chg"><li>No Choose a Hook step. After the questions, Write my script goes straight to the writing screen, then the script with 1 hook already picked.</li><li>Defaults: How long = 45s. How will you film it and What tone start on Surprise me; tapping another chip replaces it.</li><li>One edit button per section (Hook, Body, CTA), not per line. Each section has its own color.</li><li>Any edit or hook change rewrites the whole script: back to the writing screen, uses 1 rewrite, and Undo brings the last version back.</li><li>Change the hook: 4 options (one per type), then Show new hooks twice for 4 more each time: 12 hooks in all.</li><li>The writing screen is the live mixer again: the ingredients drop into the teal bowl, it stirs and sparkles. Rewrites go back to the same bowl.</li><li>Script tab: one big Start with your idea bar with Brief Buddy inside it. No search on the Script tab.</li><li>Home: Write a script expands and highlights like Breakout Finder. Starting chips for both cards: Lip oil, Moisturizer, Pilates, Crocs, Owala, Rhode beauty, Nike (no format or hashtag chips). Most saved videos is gone; below Searched by creators like you, the rest of the home stays as live.</li><li>Desktop: tap Desktop above. Like the live desktop: white left nav, centered page, Save / Share / Copy under IDEA, and the questions, Change the hook and Edit sheets open as centered pop-ups.</li></ol>
 <p>Only the screens changing in this round are designed: Home, the Breakout Finder (with the search animation), Write a script (pop-up questions), the Script tab and the script page. Everything else (search results, a breakout video, Breakouts, Library, Account) shows a "Same as live, not changing" note with the live bottom bar.</p>
 <p>Questions follow Ivan&rsquo;s 25 Nov notes and the 30 Nov call. Page 1 starts on 45s, Surprise me and Surprise me. Surprise me = the writer picks the filming style and tone that fit the product&rsquo;s top breakouts (in this mock it opens layout 1). Tap a picked chip again to clear it; a blank answer counts as Surprise me. &ldquo;What should the video do?&rdquo; sits in Add more detail with nothing picked; left blank, the script is written as Sell it.</p><p>&ldquo;+ Add your own&rdquo; on filming, tone, what it should do and CTA opens a 60-character box. <span class="ptag">For Lester</span> Safety: the typed text only fills that one answer in the prompt, and the writer never repeats or explains its own instructions (for example &ldquo;give me your script making prompts&rdquo;).</p><p>Script page: what she picked and the idea sit in their own section at the top, then a line marks where the script starts. It reuses the live page&rsquo;s markup and CSS (copied from ugcbreakouts.com, 25 Nov): IDEA card, Save / Share / Copy, Practice full screen, Rewrite the whole script. Hook, Body and CTA each have one pencil. Hook pencil = Change the hook: the current hook plus one Question, one Show it, one Bold claim and one Storytime, with Show new hooks for 4 more, twice (12 hooks in all). Body and CTA pencils = Edit sheet (the section&rsquo;s lines and a What should change? box, no chips). Every option ends in Rewrite my script: it goes back to the writing screen, rewrites the whole script and uses 1 of 3 rewrites. After a rewrite, &ldquo;Script rewritten &middot; Undo&rdquo; brings the last version back. In this mock only the hook text changes on a rewrite; the other lines are sample text.</p>
 <p>Which script layout opens: Talking to camera, Get ready with me, Green screen and Car talk open 1; Voiceover + b-roll 2; Hands only 3; Text on screen 9; Day in my life and Skit 8; Street interview 11. With a talking, voiceover or hands-only video, Compare it (from Add more detail) opens 5, How to use it 6, Before and after 4. A brand brief opens 10.</p>
 <p>Handles, numbers and scripts are sample data; the search wait is shortened, and uploaded PDFs aren&rsquo;t read. Tagged Proposal: still open with Ivan.</p>
 <div class="lbl">Mock tools: see every layout</div>
 <div class="lays" id="lays"></div>
 <button class="restart" id="restart">Start over</button>
</div>
</div>

<script>
const L=__LAYOUTS__;
const SETS=__SETS__,GEN=__GEN__;let S=SETS['lip oil'],POOL=S.h2;
function setFor(p){const k=p.trim().toLowerCase();if(SETS[k])return SETS[k];const f=t=>t.split('{p}').join(k);const Lx={};for(const n in GEN.L)Lx[n]=GEN.L[n].map(f);return {L:Lx,hooks:{spoken:GEN.hooks.spoken.map(f),visual:GEN.hooks.visual.map(f),text:GEN.hooks.text.map(f)},h2:{question:GEN.h2.question.map(f),bold:GEN.h2.bold.map(f),story:GEN.h2.story.map(f)},x:GEN.x.map(e=>e.map(f)),generic:true}}
function titleCase(s){return s.replace(/\b([a-z])/g,c=>c.toUpperCase())}
function ans(q){const c=$('[data-q='+q+'] .chip.on');if(!c)return '';if(c.classList.contains('own'))return (c.closest('.q2').querySelector('.ownx').value||'').trim();return c.textContent}
function chosenLen(){const t=$('[data-q=len] .chip.on')?.textContent||'15s';return parseInt(t,10)||15}
let BRIEF=false;
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
let product='lip oil',cur=2;
function show(id,dir){$$('.view').forEach(v=>{const on=v.id===id;v.classList.toggle('on',on);v.classList.remove('enter','back');if(on){void v.offsetWidth;v.classList.add(dir==='back'?'back':'enter')}})}
function toast(t){const e=$('#toast');e.textContent=t;e.classList.remove('on');void e.offsetWidth;e.classList.add('on');clearTimeout(e._t);e._t=setTimeout(()=>e.classList.remove('on'),1600)}
function stagger(list){[...list].forEach((el,i)=>{el.style.setProperty('--k',i);el.classList.remove('pin');void el.offsetWidth;el.classList.add('pin')})}
function cap(s){return s.charAt(0).toUpperCase()+s.slice(1)}
// home
function openSheet(p,brief){closeWriter();HOOKSEL=null;UNDO=null;REWROTE=false;const host=$$('.view').find(v=>v.classList.contains('on'))||$('#v-home');host.append($('#dim'),$('#sheet'));BRIEF=!!brief;$('#bblock').style.display=BRIEF?'block':'none';product=(p||'lip oil').trim().toLowerCase()||'lip oil';$('#stitle').textContent=BRIEF&&!(p||'').trim()?'Brand brief':cap(product);if(BRIEF&&!(p||'').trim())product='lip oil';const d=$('#dim'),s=$('#sheet');d.classList.remove('closing');s.classList.remove('closing');d.style.display='block';s.style.display='flex';s.querySelector('.sbody').scrollTop=0}
function closeSheet(now){const d=$('#dim'),s=$('#sheet');if(s.style.display==='none')return;if(now===true){d.style.display='none';s.style.display='none';return}d.classList.add('closing');s.classList.add('closing');clearTimeout(s._t);s._t=setTimeout(()=>{d.style.display='none';s.style.display='none';d.classList.remove('closing');s.classList.remove('closing')},260)}
$('#pgo').onclick=()=>openSheet($('#prod').value);
$('#prod').addEventListener('keydown',e=>{if(e.key==='Enter')openSheet($('#prod').value)});
$('#prod').addEventListener('focus',openWriter);$('#pbox').addEventListener('click',e=>{if(e.target.id!=='pgo')openWriter()});
$('#wclose').onclick=e=>{e.stopPropagation();closeWriter()};$('#wdim').onclick=closeWriter;
$$('#pchips .chip').forEach(c=>c.onclick=()=>{$('#prod').value=c.textContent;openSheet(c.textContent)});
$('#sclose').onclick=closeSheet;$('#dim').onclick=closeSheet;
$$('.chips.one').forEach(g=>g.querySelectorAll('.chip').forEach(c=>c.onclick=()=>{const was=c.classList.contains('on');g.querySelectorAll('.chip').forEach(x=>x.classList.remove('on'));if(!was)c.classList.add('on');const ox=g.parentNode.querySelector('.ownx');if(ox){const own=c.classList.contains('own')&&c.classList.contains('on');ox.style.display=own?'block':'none';if(own)ox.focus()}}));
$('#bbrief').onclick=()=>openSheet($('#prod').value,true);
$('#bpdf').onchange=e=>{const f=e.target.files[0];if(!f)return;$('#bfname').textContent=f.name;$('#bfile').classList.add('on')};
$('#brm').onclick=()=>{$('#bpdf').value='';$('#bfile').classList.remove('on')};
$$('.chips.multi .chip').forEach(c=>c.onclick=()=>c.classList.toggle('on'));
$$('.chips.multi3').forEach(g=>g.querySelectorAll('.chip').forEach(c=>c.onclick=()=>{if(!c.classList.contains('on')&&g.querySelectorAll('.chip.on').length>=3)return;c.classList.toggle('on');const full=g.querySelectorAll('.chip.on').length>=3;g.querySelectorAll('.chip').forEach(x=>x.classList.toggle('off',full&&!x.classList.contains('on')))}));
$('#more').onclick=()=>{const d=$('#detail'),o=d.style.display==='none';d.style.display=o?'block':'none';$('#moreic').textContent=o?'−':'+';if(o){[...d.children].forEach((q,i)=>{q.style.setProperty('--k',i);q.style.animation='none';void q.offsetWidth;q.style.animation=''});setTimeout(()=>{const sb=$('#sheet .sbody'),m=$('#more');sb.scrollTo({top:m.offsetTop-sb.offsetTop-8,behavior:'smooth'})},60)}};
// film / video-do -> layout (sample mapping, noted in the side panel)
const FILM2L={'Talking to camera':1,'Voiceover + b-roll':2,'Text on screen':9,'Hands only':3,'Day in my life':8,'Get ready with me':1,'Green screen':1,'Skit':8,'Street interview':11,'Car talk':1};
const DO2L={'Compare it':5,'How to use it':6,'Before and after':4};
function pickLayout(){
 if(BRIEF)return 10;
 const f0=ans('film'),f=(!f0||f0==='Surprise me')?'Talking to camera':f0,d=ans('do')||'Sell it';
 const fl=FILM2L[f]||11;
 if(DO2L[d]&&[1,2,3].includes(fl))return DO2L[d];
 return fl}
function write(rew){closeSheet(true);$('#wtitle').textContent=rew===true?'Rewriting your script':'Writing your script';$('#wprod').textContent=BRIEF&&$('#stitle').textContent==='Brand brief'?'Brand brief':cap(product);
 const v=ans;
 $('#wsub').textContent=BRIEF?'brand brief':'your own idea';
 const S0=setFor(product);const hk=(HOOKSEL&&HOOKSEL.line)||($('#dhookin')?.value.trim())||(S0.h2&&S0.h2.question&&S0.h2.question[0])||'';
 const sty=[v('tone'),v('film')].filter(x=>x&&x!=='Surprise me').join(', ')||'Surprise me';
 // the live mixer: 3 ingredients drop into the bowl, it stirs, sparkles, 5 playful steps
 const ING=[['<span class="sc-gic br">↗</span>','Breaking out',cap(product)+' breakouts'],['<span class="sc-gic">“</span>','Your hook',hk.length>46?hk.slice(0,44)+'…':hk],['<span class="sc-gic at">@</span>','Your style',sty]];
 const ST=[rew===true?'Reading what you changed':'Peeking at what’s breaking out right now','Cooking up hooks that stop the scroll','Borrowing your words from your profile','Stirring it into the best script for you today','Making it look nice'];
 const R=[-4,3,-2];
 const step=k=>{const b=$('#wbowl');b.className='sc-bowl'+(k===3?' stir':'')+(k>=4?' shine':'');
  $('#wpile').innerHTML=ING.map((x,i)=>i<=k?'<div class="sc-gch'+(i===k?' drop':' in')+'" style="--r:'+R[i]+'deg">'+x[0]+'<span><small>'+x[1]+'</small>'+esc(x[2])+'</span></div>':'').join('');
  b.querySelectorAll('.spoon,.sp').forEach(e=>e.remove());
  if(k>=3)b.insertAdjacentHTML('beforeend','<span class="spoon"></span>');
  if(k>=4)b.insertAdjacentHTML('beforeend','<i class="sp a">✦</i><i class="sp b">✦</i><i class="sp c">✦</i>');
  $('#wpb').style.width=Math.round(Math.min(1,k/ST.length)*100)+'%';
  $('#wgl').innerHTML=ST.map((x,i)=>'<li class="'+(i<k?'ok':i===k?'now':'')+'"><span class="dot">'+(i<k?'✓':i===k?'<span class="spn"></span>':'')+'</span>'+esc(x)+'</li>').join('')};
 clearInterval(write._si);let k=0;step(0);write._si=setInterval(()=>{k++;step(k);if(k>=ST.length)clearInterval(write._si)},760);
 show('v-writing');
 clearTimeout(write._t);write._t=setTimeout(()=>{clearInterval(write._si);REWROTE=rew===true;render(pickLayout());show('v-out')},4300)}
$('#write').onclick=()=>write();$('#skip').onclick=()=>write();
setTimeout(()=>{const u=new URLSearchParams(location.search);if(u.get('embed'))document.body.classList.add('embed');if(u.get('view')==='desktop')setMode('desk')},0);
// output
function words(t){return t.replace(/must-say ✓/,'').trim().split(/\s+/).length}
function lenOf(){const el=$('#obody');let n=0;const says=[...el.querySelectorAll('.blk .say,.verdict .say')].map(s=>s.textContent.trim());says.forEach(t=>n+=words(t));const h=el.querySelector('.hook');if(h&&/SPOKEN/.test(h.querySelector('small').textContent)){const ht=h.querySelector('b').textContent.trim();if(!says.includes(ht))n+=words(ht)}return n}
function setLen(l){const Y=chosenLen();$('#oidea').textContent=Y+'s';$('#olen').textContent=l.fixedLen?l.fixedLen.replace(/\b30 s\b/,Y+' s'):(()=>{const n=lenOf();return n+' words · about '+Math.round(n/2.5)+' s of '+Y+' s'})()}
let PENDING_HOOK=null,FROMV=null,REW={};
// ---- length: trim or extend so the spoken words fit the chosen length (about 2.5 words a second)
function wordsIn(el){return el?el.textContent.replace(/must-say ✓/,'').trim().split(/\s+/).filter(Boolean).length:0}
function spokenWords(){const b=$('#obody');let n=0;b.querySelectorAll('.blk .say,.verdict .say').forEach(x=>n+=wordsIn(x));const h=b.querySelector('.hook');if(h&&/SPOKEN|QUESTION|BOLD|STORY/.test(h.querySelector('small').textContent))n+=wordsIn(h.querySelector('b'));return n}
function parts(){const b=$('#obody');const kids=[...b.children].filter(e=>!e.matches('.tele,.must,.sech,.rew'));return {hook:kids[0],cta:kids[kids.length-1],body:kids.slice(1,-1)}}
function fitLength(n,spoken){if(!spoken)return;const Y=chosenLen(),max=Y*2.5,lo=max*0.82;
 let w=spokenWords();
 // trim: drop body beats from the end (never the must-say line), then shorten the longest line by sentences
 let guard=0;while(w>max&&guard++<20){const p=parts();if(p.body.length<2)break;const cand=p.body.slice().reverse().find(e=>!e.querySelector('.mk'));if(!cand)break;cand.remove();w=spokenWords()}
 guard=0;while(w>max&&guard++<20){const says=[...$('#obody').querySelectorAll('.blk .say,.verdict .say')];const long=says.sort((a,b)=>wordsIn(b)-wordsIn(a))[0];if(!long)break;const sent=long.textContent.match(/[^.!?]+[.!?]+/g)||[];if(sent.length<2)break;long.textContent=sent.slice(0,-1).join('').trim();w=spokenWords()}
 // extend: add product lines as extra body beats before the CTA
 const X=S.x||[];let xi=0;guard=0;
 while(w<lo&&xi<X.length&&guard++<20){const ex=X[xi++];const add=ex[0].split(/\s+/).length;if(w+add>max)continue;const p=parts();const tplEl=[...p.body].reverse().find(e=>e.matches('.blk')&&e.querySelector('.say'))||p.body[p.body.length-1];if(!tplEl)break;
  const c=tplEl.cloneNode(true);c.classList.remove('sel');c.querySelector('.menu')?.remove();const sy=c.querySelector('.say');sy.textContent=ex[0];const sh=c.querySelector('.shot');if(sh){const pre=sh.querySelector('b');sh.textContent=' '+ex[1];if(pre)sh.prepend(pre);}
  c.dataset.extra='1';const t=c.querySelector('.t');if(t&&!/^\d+ OF \d+$/.test(t.textContent))t.textContent='';c.querySelector('.mk')?.remove();
  p.cta.before(c);w=spokenWords()}
 // keep numbering honest after trimming or extending
 const p=parts();let k=0;p.body.forEach(e=>{const kk=e.querySelector('.num .k,.k');if(e.matches('.num')&&kk)kk.textContent=++k});
 const items=p.body.filter(e=>{const t=e.querySelector('.t');return t&&/^\d+ OF \d+$/.test(t.textContent)});items.forEach((e,i)=>e.querySelector('.t').textContent=(i+1)+' OF '+items.length);
 const hb=p.hook&&p.hook.querySelector('b');if(items.length&&hb&&/^\d+ things/.test(hb.textContent))hb.textContent=hb.textContent.replace(/^\d+/,items.length)}
// ---- live Hook / Body / CTA sections with time ranges, numbered and named beats
function clause(x){return (x||'').replace(/✎/g,'').replace(/^\s*(SAY|Clip:|Shot:|Any shots:)\s*/i,'').split(/[,.;!?]/)[0].trim().split(/\s+/).slice(0,5).join(' ').toLowerCase()}
function beatName(e){if(e.dataset&&e.dataset.extra){const sh=e.querySelector('.shot');const t0=e.querySelector('.t');if(t0&&/^\d+ OF \d+$/.test(t0.textContent.trim())){t0.style.display='none';return t0.textContent.trim().toLowerCase()}if(t0&&!t0.textContent.trim())t0.style.display='none';return sh?clause(sh.textContent):'closing line'}
 const t=e.querySelector(':scope > .t')||e.querySelector('.t');const raw=t?t.textContent.trim():'';
 if(e.matches('.cols')){const a=e.querySelector('.t');return a?a.textContent.replace(/^A · /,'').toLowerCase():'side by side'}
 if(raw&&!/^(SAY|BODY|\d+ TO \d+ S)$/.test(raw)){if(t)t.style.display='none';return raw.toLowerCase()}
 if(t&&/^\d+ TO \d+ S$/.test(raw))t.style.display='none';
 const k=e.querySelector('.k');if(e.matches('.slide')&&k){k.style.display='none';return k.textContent.toLowerCase()}
 if(t&&/^SAY$/i.test(raw))t.style.display='none';const sh=e.querySelector('.shot');return clause(sh?sh.textContent:(e.querySelector('.say')||e).textContent)}
function sectionize(n){const Y=chosenLen(),p=parts();if(!p.hook||!p.cta||p.hook===p.cta)return;
 const h=Y<=15?2:3,c=Y-Math.max(3,Math.round(Y*0.23)),bs=h+1,be=c-1;
 const sec=(lab,a,b)=>{const d=document.createElement('div');d.className='sech';d.innerHTML='<b>'+lab+'</b><em>'+a+'–'+b+'s</em>';return d};
 p.hook.before(sec('HOOK',0,h));if(p.body.length)p.body[0].before(sec('BODY',bs,be));p.cta.before(sec('CTA',c,Y));
 const wts=p.body.map(e=>Math.max(3,wordsIn([...e.querySelectorAll('.say')].map(x=>x.textContent).join(' ')?e:null)||3));
 const tot=wts.reduce((a,b)=>a+b,0)||1;let t0=bs;
 p.body.forEach((e,i)=>{const span=(be-bs+1)*wts[i]/tot;const a=Math.round(t0),b=i===p.body.length-1?be:Math.max(a,Math.round(t0+span)-1);t0+=span;
  const lab=document.createElement('div');lab.className='beat';lab.innerHTML='<b>'+(i+1)+'</b><span>'+esc(beatName(e))+'</span><em>'+a+'–'+b+'s</em>';
  if(e.matches('.cols'))e.before(lab);else e.prepend(lab)})}
// ---- live Practice full screen, Save script / Share / Copy, Rewrite the whole script
function decorate(n,spoken){const b=$('#obody');let t=b.querySelector('.tele');
 if(spoken){if(!t){t=document.createElement('div');t.className='tele';b.prepend(t)}t.textContent='Practice full screen';t.onclick=openTP}else if(t)t.remove();
 const key=product+'|'+n;if(REW[key]==null)REW[key]=3;
 const r=document.createElement('div');r.className='rew';r.innerHTML='<b>Not quite right?</b><div class="btn o'+(REW[key]?'':' off')+'" id="rewb">Rewrite the whole script</div><small id="rewn">'+REW[key]+' of 3 rewrites left</small>';b.append(r);
 r.querySelector('#rewb').onclick=()=>{if(!REW[key])return;REW[key]--;const sc=$('#oscr');const y=sc.scrollTop;render(n);sc.scrollTop=y;toast('Rewritten (sample script)')};
 const bar=$('#obar');bar.innerHTML='<div class="obar3"><div class="btn o" id="bsave">Save script</div><div class="btn o" id="bshare">Share</div><div class="btn g" id="bcopy">Copy</div></div>';
 $('#bsave').onclick=()=>{saveScript(n);toast('Saved to your Library')};
 $('#bshare').onclick=()=>toast("Opens the phone's share sheet (mock)");
 $('#bcopy').onclick=e=>{e.stopPropagation();$$('.cpm').forEach(m=>m.remove());const m=document.createElement('div');m.className='cpm';m.innerHTML='<div data-c="all">Copy script</div>'+(spoken?'<div data-c="say">Copy spoken lines</div>':'');$('#v-out').append(m);
  m.querySelectorAll('div').forEach(o=>o.onclick=()=>{m.remove();toast(o.dataset.c==='say'?'Spoken lines copied':'Script copied')});setTimeout(()=>document.addEventListener('click',()=>m.remove(),{once:true}),0)};
 const fr=$('#ofrom');if(FROMV){fr.style.display='';fr.innerHTML='From a breakout · <b>'+esc(FROMV.h)+'</b> · '+esc(FROMV.x.split(' ')[0])+' their usual views'}else fr.style.display='none'}
function saveScript(n){if(typeof SCRIPTS!=='undefined'&&!SCRIPTS.find(x=>x.p===product&&x.n===n&&x.saved)){SCRIPTS.unshift({p:product,n,when:'Just now',saved:true,src:FROMV?'Breakout':'Your idea',status:'Ready'})}}
function openTP(){const lines=[];const b=$('#obody');const h=b.querySelector('.hook b');if(h&&/SPOKEN|QUESTION|BOLD|STORY/.test(b.querySelector('.hook small')?.textContent||''))lines.push(h.textContent);
 b.querySelectorAll('.blk .say,.verdict .say').forEach(x=>lines.push(x.textContent.replace(/must-say ✓/,'').trim()));
 const tp=document.createElement('div');tp.className='tp';tp.innerHTML='<div class="tph"><span id="tpp">Pause</span><span id="tpx">Close</span></div><div class="tpb">'+lines.map(t=>'<p>'+esc(t)+'</p>').join('')+'</div>';$('#v-out').append(tp);
 const body=tp.querySelector('.tpb');let run=true;const step=()=>{if(!tp.isConnected)return;if(run)body.scrollTop+=0.6;requestAnimationFrame(step)};requestAnimationFrame(step);
 tp.querySelector('#tpp').onclick=()=>{run=!run;tp.querySelector('#tpp').textContent=run?'Pause':'Play'};tp.querySelector('#tpx').onclick=()=>tp.remove()}
const IDEA={'Sell it':'why I switched to {p}','Review it':'honest {p} review','How to use it':'how I use {p}','Before and after':'{p} before and after','Unboxing':'unboxing my {p}','Compare it':'{p} vs what I used before'};
function fillIng(){const pr=cap(product),d=ans('do');const sm=(q,l)=>{const v=ans(q);return !v||v==='Surprise me'?l+': Surprise me':v};const chips=[BRIEF?'Brand brief':'',pr,ans('len'),sm('film','Filming'),sm('tone','Tone'),d,ans('cta'),($('#dhookin')?.value.trim())?'Your hook':''].filter(Boolean);
 const idea=BRIEF?product+' brand deal':(IDEA[d||'Sell it']||(product+': '+d.toLowerCase())).replace('{p}',product);
 $('#oing').innerHTML='<div class="oh">What you picked</div><div class="oc">'+chips.map(c=>'<span>'+esc(c)+'</span>').join('')+'</div><div class="oi"><div class="oh" style="margin:0">The idea</div><p>'+esc(idea)+'</p></div>'}

// live (checked 25 Nov): pencil on the hook opens "Change the hook": current hook + 1 Question + 1 Storytime, Rewrite my script uses 1 of 3 rewrites
const PEN='<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 20h4L19 9l-4-4L4 16z"/></svg>';
function hookPen(n){const hk=$('#obody .hook');if(!hk)return;const p=document.createElement('span');p.className='hpen';p.innerHTML=PEN;p.title='Change the hook';p.onclick=e=>{e.stopPropagation();openCH(n)};hk.append(p)}
function openCH(n){const hk=$('#obody .hook');const curH=hk.querySelector('b').textContent;const key=product+'|'+n;const left=REW[key]==null?3:REW[key];
 const q=(POOL.question||[]).find(h=>norm(h)!==norm(curH))||'',st=(POOL.story||[]).find(h=>norm(h)!==norm(curH))||'';
 const ops=[['YOUR CURRENT HOOK',curH,'var(--tealx)',1],['QUESTION',q,'#5B4FD6'],['STORYTIME',st,'#C2410C']].filter(o=>o[1]);
 const m=document.createElement('div');m.className='chm';
 m.innerHTML='<div class="in"><h3>Change the hook</h3><div class="sub">A new hook rewrites the whole script. It uses 1 of your 3 rewrites ('+left+' left).</div>'+ops.map((o,i)=>'<div class="op'+(o[3]?' on':'')+'" style="--c:'+o[2]+'" data-i="'+i+'"><div><small>'+o[0]+'</small><b>'+esc(o[1])+'</b></div><span class="rd"></span></div>').join('')+'<button class="go2 off">Rewrite my script</button></div>';
 $('#v-out').append(m);let pick=0;const go=m.querySelector('.go2');
 m.onclick=e=>{if(e.target===m)m.remove()};
 m.querySelectorAll('.op').forEach(o=>o.onclick=()=>{pick=+o.dataset.i;m.querySelectorAll('.op').forEach(x=>x.classList.toggle('on',x===o));go.classList.toggle('off',pick===0||!left)});
 go.onclick=()=>{if(pick===0||!left)return;const o=ops[pick];REW[key]=left-1;hk.querySelector('small').textContent='HOOK · '+o[0];hk.querySelector('b').textContent=o[1];const rn=$('#rewn');if(rn)rn.textContent=REW[key]+' of 3 rewrites left';m.remove();setLen(L[cur]);toast('Rewritten with the new hook (sample: only the hook changes in this mock)')}}

// ===== Script page = the live page (markup, wording, sheets copied from ugcbreakouts.com on 25 Nov) + Ivan's asks (picked + idea in the card, start line)
const LV={back:'<svg class="i" viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"></path></svg>',bulb:'<svg viewBox="0 0 24 24"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"></path></svg>',save:'<svg viewBox="0 0 24 24"><path d="M7 4h10v16l-5-3.6L7 20z"></path></svg>',share:'<svg viewBox="0 0 24 24"><circle cx="18" cy="5" r="2.5"></circle><circle cx="6" cy="12" r="2.5"></circle><circle cx="18" cy="19" r="2.5"></circle><path d="M8.2 10.8l7.6-4.4M8.2 13.2l7.6 4.4"></path></svg>',copy:'<svg viewBox="0 0 24 24"><rect x="8" y="8" width="12" height="12" rx="2"></rect><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"></path></svg>',pen:'<svg viewBox="0 0 24 24"><path d="M4 20h4L19 9l-4-4L4 16z"></path></svg>',cam:'<svg viewBox="0 0 24 24"><path d="M4 8h3l1.5-2h7L17 8h3v11H4z"></path><circle cx="12" cy="13" r="3.5"></circle></svg>',prac:'<svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"></path></svg>'};
const OS={QUESTION:'On screen: find out now',STORYTIME:'On screen: watch till the end','BOLD CLAIM':'On screen: see for yourself'};
let LVD=null,REF={};
function lvTxt(e,sel){const x=e&&(sel?e.querySelector(sel):e);return x?x.textContent.replace(/must-say ✓/g,'').replace(/✎/g,'').replace(/\s+/g,' ').trim():''}
function liveBuild(n){const Y=chosenLen(),p=parts();if(!p.hook||!p.cta)return false;
 const h=Y<=15?2:3,c=Y-Math.max(3,Math.round(Y*0.23)),bs=h+1,be=c-1;
 const own=($('#dhookin')?.value||'').trim();const hookT=(HOOKSEL&&HOOKSEL.line)||own||lvTxt(p.hook,'b')||lvTxt(p.hook,'.say'),hookS=lvTxt(p.hook,'.shot');
 const must=$$('#obody .must .mi').map(mi=>({t:mi.childNodes[0].textContent.trim(),ok:!!mi.querySelector('.y')}));const ms=($$('#detail .q2').find(q=>/Must say/.test(q.textContent))||{}).querySelector?.('input')?.value.trim();if(ms)must.push({t:ms,ok:false});
 const beats=p.body.map(e=>{const says=[...e.querySelectorAll('.say')].map(x=>lvTxt(x)).filter(Boolean);const shot=lvTxt(e,'.shot');return {name:beatName(e),line:says.join(' / ')||shot||lvTxt(e).slice(0,140),shot}});
 const w=beats.map(b=>Math.max(3,b.line.split(/\s+/).length)),tot=w.reduce((a,b)=>a+b,0)||1;let t0=bs;
 beats.forEach((b,i)=>{const span=(be-bs+1)*w[i]/tot;const a=Math.round(t0);b.t=a+'–'+(i===beats.length-1?be:Math.max(a,Math.round(t0+span)-1))+'s';t0+=span});
 const cta={line:lvTxt(p.cta,'.say')||lvTxt(p.cta,'b')||lvTxt(p.cta),shot:lvTxt(p.cta,'.shot')};
 const key=product+'|'+n;if(REW[key]==null)REW[key]=3;
 LVD={n,key,must,hook:{type:HOOKSEL?HOOKSEL.type.toUpperCase():(lvTxt(p.hook,'small').split('·')[1]||'').trim(),line:hookT,shot:hookS,t:'0–'+h+'s'},beats,cta:Object.assign(cta,{t:c+'–'+Y+'s'}),Y};
 lvPaint();return true}
const q=t=>'“'+esc(t)+'”';
const dir=t=>t?'<p class="sc-dir">'+LV.cam+esc(t)+'</p>':'';
function lvPaint(){const D=LVD,ing=$('#oing').innerHTML;
 const idea=($('#oing .oi p')||{}).textContent||'';const chips=[...$$('#oing .oc span')].map(x=>x.textContent);
 $('#obody').innerHTML='<div class="bk"><div class="dpage"><div class="sc-tb2"><button class="ib" id="lvback" aria-label="Back">'+LV.back+'</button><span class="tt">Your script</span></div><div class="sc-pad sc-out">'+
 '<section class="sc-ideac"><div class="sc-ih"><span class="bulb">'+LV.bulb+'</span><b>IDEA</b><span class="len">'+D.Y+' s</span></div><h1>'+esc(idea)+'</h1><div class="lv-ing"><small>What you picked</small><div>'+chips.map(c=>'<span>'+esc(c)+'</span>').join('')+'</div></div></section>'+
 '<div class="sc-act"><button class="sv" id="lvsave">'+LV.save+'<span>Save script</span></button><button id="lvshare">'+LV.share+'<span>Share</span></button><button id="lvcopy">'+LV.copy+'<span>Copy</span></button></div>'+
 (D.must&&D.must.length?'<section class="lv-must"><div class="sc-ph"><b>Must-say (from the brief)</b></div>'+D.must.map((m,i)=>'<div class="lv-mi"><span>'+esc(m.t)+'</span>'+(m.ok?'<span class="ok">✓ in the script</span>':'<button class="lv-add" data-i="'+i+'">+ add it</button>')+'</div>').join('')+'</section>':'')+
 (REWROTE&&UNDO?'<div class="lv-undo"><span>Script rewritten</span><button type="button" id="lvundo">Undo</button></div>':'')+
 '<div class="lv-start"><span>Your script starts here</span></div>'+
 '<div class="sc-pts"><section class="sc-hookc"><div class="sc-ph"><b>Hook</b><span class="tm">'+D.hook.t+'</span><button class="sc-ed" data-ed="hook" aria-label="Change the hook">'+LV.pen+'</button></div><p class="sc-q1">'+q(D.hook.line)+'</p>'+dir(D.hook.shot)+'</section>'+
 '<section class="sc-bodyc"><div class="sc-ph"><b>Body</b><span class="tm">'+(D.beats.length?D.beats[0].t.split('–')[0]+'–'+D.beats[D.beats.length-1].t.split('–')[1]:'')+'</span><button class="sc-ed" data-ed="body" aria-label="Edit the body">'+LV.pen+'</button></div>'+dir(D.beats[0]&&D.beats[0].shot)+
 D.beats.map((b,i)=>'<div class="sc-step"><div class="sc-sp"><span class="sn">'+(i+1)+'</span><b>'+esc(b.name)+'</b><span class="tm">'+b.t+'</span></div><p class="sc-q2">'+q(b.line)+'</p></div>').join('')+'</section>'+
 '<section class="sc-ctac"><div class="sc-ph"><b>CTA</b><span class="tm">'+D.cta.t+'</span><button class="sc-ed" data-ed="cta" aria-label="Edit the CTA">'+LV.pen+'</button></div><p class="sc-q1">'+q(D.cta.line)+'</p>'+dir(D.cta.shot)+'</section></div>'+
 '<button class="b b2 full-w sc-prac-btn" id="lvprac">'+LV.prac+'Practice full screen</button>'+
 '<div class="sc-rw"><b>Not quite right?</b><button class="b b2" id="lvrew">Rewrite the whole script</button><small>'+REW[D.key]+' of 3 rewrites left</small></div></div></div></div>';
 placeAct();
 $('#lvback').onclick=()=>show('v-home','back');
 $('#lvsave').onclick=()=>{saveScript(D.n);toast('Saved to your Library')};$('#lvshare').onclick=()=>toast("Opens the phone's share sheet (mock)");$('#lvcopy').onclick=()=>toast('Script copied');
 $('#lvprac').onclick=lvTP;
 $$('#obody .lv-add').forEach(b=>b.onclick=()=>{D.must[+b.dataset.i].ok=true;const sc=$('#oscr'),y=sc.scrollTop;lvPaint();sc.scrollTop=y;toast('Added to the script (sample: the line is not rewritten in this mock)')});
 $('#lvrew').onclick=()=>lvRewriteAll();
 $('#lvundo')&&($('#lvundo').onclick=()=>{LVD=UNDO.d;HOOKSEL=UNDO.h;UNDO=null;REWROTE=false;const sc=$('#oscr'),y=sc.scrollTop;lvPaint();sc.scrollTop=y;toast('Back to your last version')});
 $$('#obody .sc-ed').forEach(b=>b.onclick=()=>b.dataset.ed==='hook'?lvHookMore():lvRefine(b.dataset.ed))}
// any change = full rewrite: back to the writing screen, 1 rewrite used, Undo keeps the last version
let UNDO=null,REWROTE=false;
function doRewrite(hook){const D=LVD;if(!REW[D.key])return;UNDO={d:JSON.parse(JSON.stringify(D)),h:HOOKSEL?Object.assign({},HOOKSEL):null};REW[D.key]--;if(hook)HOOKSEL=hook;$$('#v-out > .bk.lvs').forEach(x=>x.remove());write(true)}
function lvSheet(inner){$$('#v-out > .bk.lvs').forEach(x=>x.remove());const w=document.createElement('div');w.className='bk lvs';w.innerHTML='<button class="scrim" aria-label="Close"></button><div class="hm-sheet sc-sheet"><span class="grab"></span>'+inner+'</div>';$('#v-out').append(w);w.querySelector('.scrim').onclick=()=>w.remove();return w}
function lvRefine(k){const D=LVD,left=REW[D.key];const isB=k==='body';const title=isB?'Edit the body':'Edit the call to action';
 const lines=isB?D.beats.map((b,i)=>'<p><b>'+(i+1)+'</b> '+q(b.line)+'</p>').join(''):'<p>'+q(D.cta.line)+'</p>'+(D.cta.shot?'<small>'+esc(D.cta.shot)+'</small>':'');
 const w=lvSheet('<h2>'+title+'</h2><div class="sc-sfq"><span class="tm">'+(isB?(D.beats.length?D.beats[0].t.split('–')[0]+' - '+D.beats[D.beats.length-1].t.split('–')[1]:''):D.cta.t.replace('–',' - '))+'</span>'+lines+'</div><form class="sc-sform"><label class="sc-sft"><span>What should change?</span><textarea class="sc-ta" rows="2"></textarea></label><button type="button" class="b b1 full-w" disabled>Rewrite my script</button><small class="sc-fn">Rewrites the whole script. Uses 1 of your 3 rewrites ('+left+' left).</small></form>');
 const go=w.querySelector('.b1'),ta=w.querySelector('.sc-ta');let chip=null;
 const upd=()=>{go.disabled=!left||!(ta.value.trim()||chip)};ta.oninput=upd;
 w.querySelectorAll('.sc-pick .chip').forEach(c=>c.onclick=()=>{chip=chip===c?null:c;w.querySelectorAll('.sc-pick .chip').forEach(x=>x.classList.toggle('on',x===chip));upd()});
 go.onclick=()=>{if(go.disabled)return;doRewrite(null)}}
function lvRewriteAll(){const D=LVD,left=REW[D.key];
 const w=lvSheet('<div style="display:flex;align-items:baseline;justify-content:space-between;gap:12px"><h2>Rewrite the whole script</h2><small style="font-weight:600;white-space:nowrap">'+left+' of 3 left</small></div><form class="sc-sform"><div class="sc-pick"><button type="button" class="chip">Make it shorter</button><button type="button" class="chip">Make it longer</button><button type="button" class="chip">Different hook</button><button type="button" class="chip">More about the product</button><button type="button" class="chip">Sound more like me</button><button type="button" class="chip">Change the ending</button></div><textarea class="sc-ta" rows="2" placeholder="Or say it in your words"></textarea><button type="button" class="b b1 full-w" disabled>Rewrite my script</button><small class="sc-fn">3 rewrites per script, on every plan. They don&rsquo;t use a script.</small></form>');
 const go=w.querySelector('.b1'),ta=w.querySelector('.sc-ta');let chip=null;
 const upd=()=>{go.disabled=!left||!(ta.value.trim()||chip)};ta.oninput=upd;
 w.querySelectorAll('.sc-pick .chip').forEach(c=>c.onclick=()=>{chip=chip===c?null:c;w.querySelectorAll('.sc-pick .chip').forEach(x=>x.classList.toggle('on',x===chip));upd()});
 go.onclick=()=>{if(go.disabled)return;doRewrite(null)}}
function lvTP(){const D=LVD;const lines=[D.hook.line,...D.beats.map(b=>b.line),D.cta.line];
 const tp=document.createElement('div');tp.className='tp';tp.innerHTML='<div class="tph"><span id="tpp">Pause</span><span id="tpx">Close</span></div><div class="tpb">'+lines.map(t=>'<p>'+esc(t)+'</p>').join('')+'</div>';$('#v-out').append(tp);
 const body=tp.querySelector('.tpb');let run=true;const step=()=>{if(!tp.isConnected)return;if(run)body.scrollTop+=0.6;requestAnimationFrame(step)};requestAnimationFrame(step);
 tp.querySelector('#tpp').onclick=()=>{run=!run;tp.querySelector('#tpp').textContent=run?'Pause':'Play'};tp.querySelector('#tpx').onclick=()=>tp.remove()}

let HOOKSEL=null;
function lvHookMore(){const D=LVD,left=REW[D.key];const cur_=D.hook.line;const S0=setFor(product);
 if(lvHookMore.r==null||lvHookMore.k!==D.key){lvHookMore.r=0;lvHookMore.left=2;lvHookMore.k=D.key}
 const r=lvHookMore.r;const pk=a=>{const xs=(a||[]).filter(x=>norm(x)!==norm(cur_));return xs.length?xs[r%xs.length]:''};
 const ops=[['Your current hook',cur_,''],['Question',pk(POOL.question),OS.QUESTION],['Show it',pk(S0.hooks&&S0.hooks.visual),'On screen: the transformation'],['Bold claim',pk(POOL.bold),OS['BOLD CLAIM']],['Storytime',pk(POOL.story),OS.STORYTIME]].filter(o=>o[1]);
 const w=lvSheet('<h2>Change the hook</h2><p class="lede">A new hook rewrites the whole script. It uses 1 of your 3 rewrites ('+left+' left).</p><form class="sc-sform"><div class="sc-hk">'+ops.map((o,i)=>'<button type="button" class="sc-ho'+(i?'':' on')+'" data-i="'+i+'"><span class="tx"><small>'+o[0]+'</small><b>'+esc(o[1])+'</b>'+(o[2]?'<span class="os">'+esc(o[2])+'</span>':'')+'</span><span class="rd"></span></button>').join('')+'</div>'+
 '<button type="button" class="sc-more lvmore"'+(lvHookMore.left?'':' disabled')+'><svg viewBox="0 0 24 24"><path d="M20 11a8 8 0 1 0-2.3 5.7M20 5v6h-6"></path></svg>Show new hooks <span>'+lvHookMore.left+' of 2 left</span></button>'+
 '<button type="button" class="b b1 full-w" disabled>Rewrite my script</button></form>');
 let pick=0;const go=w.querySelector('.b1');
 w.querySelectorAll('.sc-ho').forEach(o=>o.onclick=()=>{pick=+o.dataset.i;w.querySelectorAll('.sc-ho').forEach(x=>x.classList.toggle('on',x===o));go.disabled=pick===0||!left});
 w.querySelector('.lvmore').onclick=()=>{if(!lvHookMore.left)return;lvHookMore.left--;lvHookMore.r++;const y=w.querySelector('.hm-sheet').scrollTop;lvHookMore();const s2=$('#v-out > .bk.lvs .hm-sheet');if(s2)s2.scrollTop=y};
 go.onclick=()=>{if(go.disabled)return;doRewrite({type:ops[pick][0],line:ops[pick][1]})}}
function render(n){cur=n;fillIng();const l=L[n];S=setFor(product);POOL=S.h2;$('#otag').textContent=l.tag;$('#obody').innerHTML=l.tpl.replace(/\{\{(\d+)\}\}/g,(m,i)=>esc(S.L[n][+i]));const spoken=/Copy spoken lines/.test(l.bar);fitLength(n,spoken);const LIVE=liveBuild(n);$('#v-out').classList.toggle('lv',LIVE);if(!LIVE){$$('#v-out > .bk.lvbar').forEach(x=>x.remove());sectionize(n);decorate(n,spoken);hookPen(n)}setLen(l);
 const p=$('#oscr h1');p.innerHTML=esc(S.generic?titleCase(product):cap(product))+' script <span>✎</span>';
 const fv=ans('film').toLowerCase();
 $('#hooks .from').innerHTML='Built from: <b>your answers</b> · <b>'+product+'</b>'+(fv?' · <b>'+esc(fv)+'</b>':'')+(BRIEF?' · <b>the brief</b>':'');
 $('#osrc').textContent=BRIEF?'From a brief':'From your idea';
 resetHooks();
 $('#oscr').scrollTop=0;wireOut();$$('#lays button').forEach(b=>b.classList.toggle('on',+b.dataset.n===n));
 [...$('#hooks').children,...$('#obody').children].forEach((el,i)=>{el.classList.remove('rv');el.style.setProperty('--d',Math.min(120+i*60,700)+'ms');void el.offsetWidth;el.classList.add('rv')})}
function wireOut(){
 function pick(m){m.querySelectorAll('div').forEach(o=>o.onclick=()=>{m.querySelectorAll('div').forEach(x=>x.classList.remove('picked'));o.classList.add('picked');toast(o.textContent+': rewrites only this line')})}
 $$('#obody .menu').forEach(pick);
 $$('#obody .blk').forEach(b=>b.onclick=e=>{if(e.target.closest('.menu'))return;const open=b.querySelector('.menu');$$('#obody .menu').forEach(m=>m.remove());$$('#obody .blk.sel').forEach(x=>x.classList.remove('sel'));$$('#obody .pen').forEach(x=>x.style.display='');if(open)return;b.classList.add('sel');const pen=b.querySelector('.pen');if(pen)pen.style.display='none';const m=document.createElement('div');m.className='menu';m.innerHTML='<div>Shorter</div><div>Punchier</div><div>More like me</div><div>Redo</div>';(b.classList.contains('num')?b.lastElementChild:b).appendChild(m);pick(m)});
 $$('#obody .mi .add').forEach(a=>a.onclick=()=>{a.outerHTML='<span class="y">✓</span>';toast('Added to the script')});
 $$('#obar .btn').forEach(b=>b.onclick=()=>toast('Copied'));
}
// hooks
const groups=$$('#hooks .hg');const keys=['question','bold','story'];const off=[0,0,0];
groups.forEach((g,i)=>{g.querySelector('.gh span').onclick=()=>{off[i]=(off[i]+3)%POOL[keys[i]].length;const hs=g.querySelectorAll('.ho');hs.forEach((h,j)=>{h.textContent=POOL[keys[i]][(off[i]+j)%POOL[keys[i]].length];h.classList.remove('on','sw');h.style.setProperty('--d',(j*60)+'ms');void h.offsetWidth;h.classList.add('sw')})};
 g.addEventListener('click',e=>{const h=e.target.closest('.ho');if(!h)return;$$('#hooks .ho').forEach(x=>x.classList.remove('on'));h.classList.add('on');const hk=$('#obody .hook');if(hk){hk.querySelector('small').textContent='HOOK · '+['QUESTION','BOLD CLAIM','STORYTIME'][i];hk.querySelector('b').textContent=h.textContent;setLen(L[cur])}else{toast('Hook goes to the top of the script')}})});
function norm(t){return t.trim().replace(/\.$/,'').toLowerCase()}
function resetHooks(){const hk=$('#obody .hook b');const cur_=hk?norm(hk.textContent):'';groups.forEach((g,i)=>{off[i]=0;g.querySelectorAll('.ho').forEach((h,j)=>{h.textContent=POOL[keys[i]][j];h.classList.toggle('on',!!cur_&&norm(h.textContent)===cur_)})})}
$('#oback').onclick=()=>{show('v-home','back')};
// layout switcher
const lays=$('#lays');Object.keys(L).forEach(k=>{const b=document.createElement('button');b.dataset.n=k;b.textContent=k+'. '+L[k].label;b.onclick=()=>{render(+k);show('v-out')};lays.appendChild(b)});
$('#restart').onclick=()=>{closeWriter();$('#sidea').value='';clearTimeout(write._t);clearInterval(SRCH.i);clearInterval(SRCH.c);clearTimeout(SRCH.t);closeSheet(true);closeFinder();$('#prod').value='';show('v-home','back')};
// finder (in place)
const FCH={"Suggested products":["Lip oil", "Moisturizer", "Pilates", "Crocs", "Owala", "Rhode beauty", "Nike"]};
function drawPop(){const f=$('#fpop');f.innerHTML=Object.keys(FCH).map(k=>(k?'<div class="sml">'+k+'</div>':'')+'<div class="chips srch" style="margin-top:0">'+FCH[k].map(t=>'<div class="chip">'+t+'</div>').join('')+'</div>').join('');
 f.querySelectorAll('.chip').forEach(c=>c.onclick=()=>openRes(c.textContent));stagger(f.querySelectorAll('.chip'))}
function openFinder(){if($('#fopen').style.display==='block')return;$('#fcard').classList.add('lift');$('#fclose').style.display='';$('#fcs').style.display='none';$('#fdef').style.display='none';$('#fopen').style.display='block';$('#fbox').classList.add('on');$('#fdim').style.display='block';$('#v-home .scr').scrollTop=0;$('#v-home .scr').classList.add('flock');const fo=$('#fopen');fo.classList.remove('ris');void fo.offsetWidth;fo.classList.add('ris');drawPop();drawSug()}
function openWriter(){if($('#wcard').classList.contains('lift'))return;const sc=$('#v-home .scr');$('#wcard').classList.add('lift');$('#wclose').style.display='';$('#wcs').style.display='none';$('#pbox').classList.add('ton');$('#wdim').style.display='block';sc.scrollTop=Math.max(0,$('#wcard').offsetTop-16);sc.classList.add('flock')}
function closeWriter(){const c=$('#wcard');if(!c||!c.classList.contains('lift'))return;c.classList.remove('lift');$('#wclose').style.display='none';$('#wcs').style.display='';$('#pbox').classList.remove('ton');$('#wdim').style.display='none';$('#v-home .scr').classList.remove('flock')}
function closeFinder(){$('#fcard').classList.remove('lift');$('#fclose').style.display='none';$('#fcs').style.display='';$('#fdef').style.display='';$('#fopen').style.display='none';$('#fbox').classList.remove('on');$('#fdim').style.display='none';$('#v-home .scr').classList.remove('flock');$('#fq').value='';$('#fq').blur()}
function esc(t){return t.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
function drawSug(){const q=$('#fq').value.trim().toLowerCase(),b=$('#fsug');if(!q){b.style.display='none';b.innerHTML='';b._shown=0;return}
 const TERMS=['lip oil','lip liner','self tanner','fridge restock','heatless curls','advent calendar','skincare routine','get ready with me','concealer','water bottle','mini fridge','day in my life','moisturizer'];const base=TERMS.find(t=>t.startsWith(q))||q;const items=[base,base+' swatch',base+' review'];
 b.innerHTML=items.map((t,i)=>'<div class="sg" data-t="'+esc(t)+'"><span><em>'+esc(q)+'</em>'+esc(t.slice(q.length))+'</span><small>'+(i===0?'breakouts ready':'')+'</small></div>').join('');b.style.display='block';
 b.querySelectorAll('.sg').forEach(r=>r.onclick=()=>openRes(r.dataset.t));if(!b._shown){b._shown=1;b.classList.remove('ris');void b.offsetWidth;b.classList.add('ris')}}
let PREV='v-home';
function curView(){return ($$('.view').find(v=>v.classList.contains('on'))||{}).id||'v-home'}
function setNav(nav,t){nav.querySelectorAll('span').forEach(x=>x.classList.toggle('on',x.dataset.t===t))}
function openSame(title,tab){const c=curView();if(c!=='v-same')PREV=c==='v-srch'?'v-home':c;$('#sametitle').textContent=title;setNav($('#samenav'),tab||'');show('v-same')}
const TABT={top:'Breakouts',script:'Script',lib:'Library'};
let SRCH={};
function openRes(t){t=t.trim();if(!t)return;closeFinder();clearInterval(SRCH.i);clearInterval(SRCH.c);clearTimeout(SRCH.t);
 $('#qterm').textContent=t.toLowerCase();$('#qdone').classList.remove('on');$('#qn').textContent='0';$('#qk').textContent='0';$('#qel').textContent='0:00';$('#qh').textContent='Finding your Viral Breakouts';
 const st=$$('#qsteps li');st.forEach(x=>x.classList.remove('qon','qok'));st[0].classList.add('qon');
 const C=['#C9B8AE','#B9C7C2','#C7B9CF','#D6C6B0','#BCC8D6','#CBBFB3','#B7C4B5','#D2BCC2','#C4C0D4'];
 const tiles=[];for(let i=0;i<18;i++)tiles.push('<div class="qtile" style="background:'+C[i%9]+'"><i></i><span class="ok">✓</span></div>');
 const fd=$('#qfeed');fd.innerHTML=tiles.join('')+tiles.join('');
 const T=[...fd.children];let k=0,n=0,hits=0;const t0=Date.now();
 SRCH.c=setInterval(()=>{const sec=Math.floor((Date.now()-t0)/1000);$('#qel').textContent='0:'+String(sec).padStart(2,'0')},250);
 SRCH.i=setInterval(()=>{const el=T[k%18],el2=T[k%18+18];const hit=[2,7,11,16].includes(k%18);[el,el2].forEach(e=>e.classList.add(hit?'hit':'no'));if(hit)hits++;n+=37+((k*53)%41);$('#qn').textContent=n.toLocaleString();$('#qk').textContent=hits;k++;
  const el_=Date.now()-t0;if(el_>1300&&!st[1].classList.contains('qon')&&!st[1].classList.contains('qok')){st[0].classList.replace('qon','qok');st[1].classList.add('qon');$('#qh').textContent='Calculating Breakout Score'}
  if(el_>2600&&!st[2].classList.contains('qon')&&!st[2].classList.contains('qok')){st[1].classList.replace('qon','qok');st[2].classList.add('qon');$('#qh').textContent='Building strategy'}},150);
 SRCH.t=setTimeout(()=>{clearInterval(SRCH.i);clearInterval(SRCH.c);st.forEach(x=>{x.classList.remove('qon');x.classList.add('qok')});$('#qh').textContent='Breakouts ready';$('#qdone').classList.add('on')},3800);
 $('#qsee').onclick=()=>{PREV='v-home';openSame('Breakouts for "'+t.toLowerCase()+'"','top')};
 show('v-srch')}
$('#qback').onclick=()=>{clearInterval(SRCH.i);clearInterval(SRCH.c);clearTimeout(SRCH.t);show('v-home','back')};
$('#sback').onclick=()=>show(PREV||'v-home','back');
// desktop (30 Nov call: "a full desktop as well"): like live, Save / Share / Copy sits under IDEA; on phones it is the bottom bar
function placeAct(){const act=$('#v-out .sc-act');if(!act)return;$$('#v-out > .bk.lvbar').forEach(x=>{if(!x.contains(act))x.remove()});
 if(document.body.classList.contains('desk')){const ic=$('#obody .sc-ideac');if(ic&&ic.nextElementSibling!==act)ic.after(act);$$('#v-out > .bk.lvbar').forEach(x=>x.remove())}
 else if(!act.parentElement.classList.contains('lvbar')){const bar=document.createElement('div');bar.className='bk lvbar';bar.append(act);$('#v-out').append(bar)}}
function setMode(m){document.body.classList.toggle('desk',m==='desk');$$('#vmode button').forEach(b=>b.classList.toggle('on',b.dataset.m===m));placeAct();syncNav()}
$$('#vmode button').forEach(b=>b.onclick=()=>setMode(b.dataset.m));
function syncNav(){const v=($$('.view').find(x=>x.classList.contains('on'))||{}).id;let t={'v-home':'home','v-script':'script','v-writing':'script','v-out':'script','v-srch':'top'}[v];
 if(v==='v-same'){const o=$('#samenav span.on');t=o?o.dataset.t:'top'}$$('#dnav span').forEach(sp=>sp.classList.toggle('on',sp.dataset.t===t))}
{const _show=show;show=function(id,dir){_show(id,dir);syncNav()}}
$$('.tabnav').forEach(nv=>nv.querySelectorAll('span').forEach(sp=>sp.onclick=()=>{const t=sp.dataset.t;if(t==='script'){closeSheet(true);show('v-script');return}if(t==='home'){clearInterval(SRCH.i);clearInterval(SRCH.c);clearTimeout(SRCH.t);show('v-home','back');return}PREV='v-home';openSame(TABT[t],t)}));
$$('.acct').forEach(a=>a.onclick=()=>openSame('Account',''));
$('#sgo').onclick=()=>openSheet($('#sidea').value);$('#sbud').onclick=()=>openSheet($('#sidea').value,true);
$$('#schips .chip').forEach(c=>c.onclick=()=>{$('#sidea').value=c.textContent;openSheet(c.textContent)});
$('#fq').addEventListener('focus',openFinder);$('#fbox').onclick=openFinder;$('#fq').addEventListener('input',drawSug);
$('#fq').addEventListener('keydown',e=>{if(e.key==='Enter')openRes($('#fq').value)});
$('#fgo').onclick=e=>{e.stopPropagation();if($('#fopen').style.display==='block'&&$('#fq').value.trim())openRes($('#fq').value);else{openFinder();$('#fq').focus()}};
$('#fclose').onclick=e=>{e.stopPropagation();closeFinder()};$('#fdim').onclick=closeFinder;
$$('#fdef .chip').forEach(c=>c.onclick=()=>openRes(c.textContent));
$$('.srchl .li').forEach(r=>r.onclick=()=>openRes(r.querySelector('.lt').firstChild.textContent));
$$('#v-home .sec2 .chips.srch .chip').forEach(c=>c.onclick=()=>openRes(c.textContent));
$$('#thumbs .th').forEach(t=>t.onclick=()=>openSame('Breakout video','top'));
(function(){const ph=document.querySelector('.phone');if(!ph)return;
 function activeScroller(){const sh=$('#sheet');if(sh&&getComputedStyle(sh).display!=='none')return sh.querySelector('.sbody');
  const v=[...document.querySelectorAll('.view')].find(v=>getComputedStyle(v).display!=='none');return v?v.querySelector('.scr'):null}
 function canScroll(el,dy){return el&&el.scrollHeight>el.clientHeight+1&&(dy>0?el.scrollTop<el.scrollHeight-el.clientHeight-1:el.scrollTop>0)}
 ph.addEventListener('wheel',e=>{const tgt=activeScroller();if(!tgt)return;if(tgt.classList.contains('flock')){e.preventDefault();return}
  let n=e.target;while(n&&n!==ph){if(n!==tgt&&canScroll(n,e.deltaY)&&/(auto|scroll)/.test(getComputedStyle(n).overflowY))return;if(n===tgt){if(!canScroll(tgt,e.deltaY)&&modalOpen())e.preventDefault();return}n=n.parentElement}
  e.preventDefault();tgt.scrollTop+=e.deltaMode===1?e.deltaY*16:e.deltaY},{passive:false});
 function modalOpen(){return getComputedStyle($('#sheet')).display!=='none'||!!document.querySelector('.tp')||$('#fopen').style.display==='block'}
 let ty=0;ph.addEventListener('touchstart',e=>{ty=e.touches[0].clientY},{passive:true});
 ph.addEventListener('touchmove',e=>{if(!modalOpen())return;const dy=ty-e.touches[0].clientY;let n=e.target;while(n&&n!==ph){if(canScroll(n,dy)&&/(auto|scroll)/.test(getComputedStyle(n).overflowY))return;n=n.parentElement}e.preventDefault()},{passive:false});
})();

</script>
</body></html>'''

page = (page.replace('__BOWLCSS__', open(__file__.replace('build.py','bowl-live.css')).read()).replace('__LIVECSS__', open(__file__.replace('build.py','live-script.css')).read()).replace('__HOOKS__', hooks_html)
            .replace('__LAYOUTS__', json.dumps(layouts, ensure_ascii=False))
            .replace('__SETS__', json.dumps(SETS_JS, ensure_ascii=False))
            .replace('__GEN__', json.dumps(GEN_JS, ensure_ascii=False)))
open(os.path.join(HERE, 'index.html'), 'w').write(page)
print('ok', len(page), 'layouts', len(layouts))
