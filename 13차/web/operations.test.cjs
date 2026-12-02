'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const op = require('./operations.js');
// 현재 운영 막대의 직접 선택자 계약만 검사한다. 일반 CSS 파서가 아니다.
// 미지원 직접 타깃·조건부 배경은 무시하지 않고 실패시켜 별도 CSSOM 검토를 요구한다.
function progressBackground(cssText, theme, target) {
  const css=cssText.replace(/\/\*[\s\S]*?\*\//g,'');
  for (const block of css.matchAll(/@(?:media|supports|container)[^{]*\{([\s\S]*?)\n\}/g)) {
    assert.doesNotMatch(block[1],/\.ops-(?:training|collection|meter)[^{}]*\{[^{}]*background(?:-image)?\s*:/,
      '조건부 진행 배경은 별도 CSSOM 검토가 필요합니다');
  }
  let winner=null,order=0;
  for (const rule of css.matchAll(/([^{}]+)\{([^{}]*)\}/g)) {
    for (const declaration of rule[2].matchAll(/(?:^|;)\s*background(?:-image)?\s*:\s*([^;]+)/g)) {
      const important=/!important\s*$/.test(declaration[1]);
      const value=declaration[1].replace(/!important\s*$/,'').replace(/\s+/g,'').toLowerCase();
      order++;
      for (const raw of rule[1].split(',')) {
        const selector=raw.trim().replace(/\s*>\s*/g,'>');
        if (!/\.ops-(?:training|collection|meter)\b/.test(selector) || !/\bspan\b/.test(selector)) continue;
        const match=selector.match(/^(?:(html)?\[data-theme=(?:"(light|dark)"|'(light|dark)'|(light|dark))\]\s+)?\.ops-(training|collection|meter)>span$/);
        assert.ok(match,`지원하지 않는 진행 배경 선택자: ${selector}`);
        const selectedTheme=match[2]||match[3]||match[4];
        if ((selectedTheme && selectedTheme!==theme) || (match[5]!==target && match[5]!=='meter')) continue;
        const rank=[Number(important),1+Number(Boolean(selectedTheme)),1+Number(Boolean(match[1])),order];
        const wins=!winner || rank.some((v,i)=>v>winner.rank[i] && rank.slice(0,i).every((x,j)=>x===winner.rank[j]));
        if (wins) winner={value,rank};
      }
    }
  }
  assert.ok(winner,`${theme} ${target} 진행 배경 없음`);
  return winner.value;
}
function assertProgressPalettes(css) {
  for (const theme of ['light','dark']) {
    const training=progressBackground(css,theme,'training');
    const collection=progressBackground(css,theme,'collection');
    assert.notEqual(training,collection,`${theme}: 두 실제 진행 막대의 최종 배경이 같습니다`);
    assert.equal(training,'linear-gradient(90deg,#4168d6,#9271c5)',`${theme}: 학습 막대 색 계약`);
    assert.equal(collection,'linear-gradient(90deg,#547ee3,#80cbe8)',`${theme}: 수집 막대 색 계약`);
  }
}
const NOW = Date.parse('2026-12-02T22:00:00Z');
const stamp = new Date(NOW).toISOString();
function payload(state = 'running') {
  return {control:{state, instance:'pid:123:start', token:'token', scope:'whole_service', paused_seconds:120,
    can_pause:true, can_resume:true, can_stop:true}, observed_at:stamp, data_bytes:1500000000,
    progress:{training:{state:'training', done:2,total:8,unit:'후보',eta_seconds:3600,
      eta_low_seconds:3000,eta_high_seconds:4000,estimated_end:'2026-12-02T23:00:00Z',rate:0.01,reason:'실측',observed_at:stamp},
    collection:{state:'collecting',done:125,total:null,unit:'행',eta_seconds:100,estimated_end:stamp,observed_at:stamp}},
    checkpoint:{state:'staged',new_fits:null,reused_fits:null,note:'별도 시험 검증 · 현재12차 미적용'}};
}
test('유한 후보 분모만 진행률과 서울 시간 ETA로 표시', () => {
  const view = op.viewModel(payload(), {now:NOW});
  assert.equal(view.training.ratio,0.25);
  assert.match(view.training.count,/2 \/ 8 후보/);
  assert.match(view.training.eta,/시간/);
  assert.match(view.training.end,/2026.*12.*03.*Asia\/Seoul/);
  assert.equal(view.collection.ratio,null);
  assert.match(view.collection.eta,/미확정/);
  assert.doesNotMatch(view.collection.end,/2026/);
});
test('작은 양의 관측 속도를 0으로 표시하지 않고 진행률은 한 자리 소수', () => {
  const view=op.viewModel(payload(),{now:NOW});
  assert.equal(view.training.percent,'25.0%');
  assert.match(view.training.rate,/36.*후보\/시간/);
});
test('대기·중지·오류·일시정지와 오래된 자료는 과거 ETA를 숨김', () => {
  for (const state of ['waiting','stopped','error','failed','paused','idle','waiting_data']) {
    const p = payload(); p.progress.training.state = state;
    assert.equal(op.viewModel(p,{now:NOW}).training.end,'예상 종료 미확정');
  }
  for (const state of ['paused','stopping','stopped','changed','unavailable']) {
    assert.equal(op.viewModel(payload(state),{now:NOW}).training.end,'예상 종료 미확정');
  }
  for (const options of [{now:NOW+10001},{now:NOW,failed:true}]) {
    const view=op.viewModel(payload(),options);
    assert.deepEqual(view.allowed,{pause:false,resume:false,stop:false});
    assert.equal(view.training.end,'예상 종료 미확정');
  }
  const p=payload(); p.progress.training.observed_at=new Date(NOW-10001).toISOString();
  assert.equal(op.viewModel(p,{now:NOW}).training.end,'예상 종료 미확정');
});
test('상태·권한·인스턴스·범위·토큰을 함께 검사', () => {
  assert.deepEqual(op.viewModel(payload(),{now:NOW}).allowed,{pause:true,resume:false,stop:true});
  assert.deepEqual(op.viewModel(payload('paused'),{now:NOW}).allowed,{pause:false,resume:true,stop:true});
  for (const edit of [p=>p.control.instance=null,p=>p.control.token='',p=>p.control.scope='training',p=>p.control.can_pause=false]) {
    const p=payload(); edit(p); assert.equal(op.viewModel(p,{now:NOW}).allowed.pause,false);
  }
  assert.equal(op.viewModel(payload(),{now:NOW,pending:true}).allowed.stop,false);
});
test('잘못된 분모와 누락된 체크포인트 수치는 꾸미지 않음', () => {
  for (const total of [null,0,-1,Infinity,1,2.5]) {
    const p=payload(); p.progress.training.total=total;
    assert.equal(op.viewModel(p,{now:NOW}).training.ratio,null);
  }
  const view=op.viewModel(payload(),{now:NOW});
  assert.match(view.checkpoint,/미확인/);
  assert.match(view.checkpoint,/현재12차 미적용/);
  assert.doesNotMatch(view.checkpoint,/신규 0/);
});
test('용량은 MB·GB·TB, 시간은 분·시간·일이며 null은 미확정', () => {
  assert.equal(op.bytes(0),'0 MB');
  assert.equal(op.bytes(1500000),'1.5 MB');
  assert.equal(op.bytes(1500000000),'1.5 GB');
  assert.equal(op.bytes(1500000000000),'1.5 TB');
  assert.equal(op.bytes(null),'용량 미확인');
  assert.match(op.duration(30),/분/);
  assert.match(op.duration(7200),/시간/);
  assert.match(op.duration(172800),/일/);
  assert.equal(op.duration(null),'미확정');
});
function clock() {
  const timers=new Map(); let id=0;
  return {timers,schedule:(fn,ms)=>{timers.set(++id,{fn,ms}); return id;},cancel:id=>timers.delete(id)};
}
test('1초 폴링은 중복되지 않고 실패 후에도 1초, dispose 후 갱신 없음', async () => {
  const c=clock(); let resolve, calls=0, received=0;
  const poll=op.createPoller({...c,fetcher:()=>{calls++;return new Promise(r=>resolve=r);},onData:()=>received++,onError:()=>{}});
  const first=poll.request(); await poll.request(); assert.equal(calls,1);
  resolve({ok:true,json:async()=>payload()}); await first;
  assert.equal(received,1); assert.ok([...c.timers.values()].some(t=>t.ms===1000));
  const second=poll.request(); poll.dispose(); resolve({ok:true,json:async()=>payload()}); await second;
  assert.equal(received,1); assert.equal(c.timers.size,0);
  const failed=op.createPoller({...c,fetcher:async()=>{throw Error('offline');},onData:()=>{},onError:()=>received++});
  await failed.request(); assert.equal(received,2); assert.ok([...c.timers.values()].some(t=>t.ms===1000)); failed.dispose();
});
test('명시적 제어 요청에만 JSON POST, 동일 인스턴스와 UUID, 중지는 확인 필수', async () => {
  const requests=[]; let resolve; const changes=[];
  const session=op.createSession({now:()=>NOW,uuid:()=> 'uuid-1',onChange:s=>changes.push(s),
    fetcher:(url,opts)=>{requests.push({url,opts});return new Promise(r=>resolve=r);}});
  session.update(payload()); assert.equal(requests.length,0);
  assert.equal(await session.act('stop'),false); assert.equal(requests.length,0);
  const running=session.act('pause'); assert.equal(session.snapshot().pending,true);
  assert.equal(await session.act('pause'),false); assert.equal(requests.length,1);
  assert.equal(requests[0].url,'/api/control');
  assert.equal(requests[0].opts.headers['Content-Type'],'application/json');
  assert.deepEqual(JSON.parse(requests[0].opts.body),{action:'pause',instance:'pid:123:start',token:'token',request_id:'uuid-1'});
  resolve({ok:true,json:async()=>({ok:true,control:payload('paused').control})}); await running;
  const resumed=session.act('resume');
  assert.equal(JSON.parse(requests[1].opts.body).instance,'pid:123:start');
  resolve({ok:true,json:async()=>({ok:true,control:payload().control})}); await resumed;
  const stopped=session.act('stop',true);
  assert.equal(JSON.parse(requests[2].opts.body).confirm,true);
  resolve({ok:true,json:async()=>({ok:true,control:payload('stopped').control})}); await stopped;
  assert.equal(await session.act('resume'),false);
});
test('409/403/500 원문 오류 표시 및 성공한 새 조회까지 제어 잠금', async () => {
  for (const status of [409,403,500]) {
    const session=op.createSession({now:()=>NOW,uuid:()=> 'uuid',onChange:()=>{},
      fetcher:async()=>({ok:false,status,json:async()=>({error:'instance changed <unsafe>'})})});
    session.update(payload()); await session.act('pause');
    assert.match(session.snapshot().error,/instance changed <unsafe>/);
    assert.equal(session.snapshot().failed,true);
    assert.equal(await session.act('pause'),false);
    session.update(payload()); assert.equal(session.snapshot().failed,false);
  }
});
test('조회와 POST 경합에서 늦은 조회는 제어 결과를 덮어쓰지 않음', async () => {
  const session=op.createSession({now:()=>NOW,uuid:()=> 'uuid',onChange:()=>{},
    fetcher:async()=>({ok:true,json:async()=>({ok:true,control:payload('paused').control})})});
  session.update(payload()); const old=session.version();
  await session.act('pause'); session.update(payload(),old);
  assert.equal(session.snapshot().data.control.state,'paused');
});
test('동결된 확인창의 대상이 바뀌면 중지 요청을 보내지 않음', async () => {
  let calls=0;
  const session=op.createSession({now:()=>NOW,uuid:()=> 'uuid',onChange:()=>{},fetcher:async()=>{calls++;}});
  session.update(payload()); const target=session.target();
  const changed=payload(); changed.control.instance='pid:456:start'; session.update(changed);
  assert.equal(await session.act('stop',true,target),false); assert.equal(calls,0);
});
test('삽입 위치·Lucide·접힌 설명·중지 확인 접근성·기존 토큰을 보존', () => {
  assert.match(op.markup,/data-lucide="pause"/);
  assert.match(op.markup,/data-lucide="play"/);
  assert.match(op.markup,/data-lucide="flag"/);
  assert.match(op.markup,/<details/);
  assert.doesNotMatch(op.markup,/<details[^>]* open/);
  assert.match(op.markup,/<dialog[^>]*aria-labelledby/);
  assert.match(op.markup,/강제 매도/);
  assert.match(op.markup,/같은 PID/);
  assert.match(op.markup,/부스팅/);
  const source=fs.readFileSync(require.resolve('./operations.js'),'utf8');
  assert.match(source,/insertAdjacentElement\('afterend'/);
  assert.doesNotMatch(source,/\/api\/(status|order|restart)/);
  const css=fs.readFileSync(__dirname+'/operations.css','utf8');
  assert.match(css,/var\(--color-/); assert.match(css,/:focus-visible/);
  assert.match(css,/@media/); assert.match(css,/prefers-reduced-motion/);
  assertProgressPalettes(css);
});
async function mounted() {
  const elements=new Map(), requests=[], intervals=[]; let icons=0, focused=null;
  const c=clock();
  class Element {
    constructor() { this.handlers={}; this.dataset={}; this.style={}; this.attributes={}; this.disabled=false; this.open=false; }
    set id(value) { this.name=value; elements.set(value,this); }
    get id() { return this.name; }
    set innerHTML(value) {
      for (const match of value.matchAll(/id="([^"]+)"/g)) { const el=new Element(); el.id=match[1]; }
    }
    setAttribute(key,value) { this.attributes[key]=value; }
    removeAttribute(key) { delete this.attributes[key]; }
    addEventListener(key,fn) { this.handlers[key]=fn; }
    showModal() { this.open=true; }
    close() { this.open=false; }
    focus() { focused=this.id; }
  }
  const anchor={insertAdjacentElement:(position,el)=>{assert.equal(position,'afterend');assert.equal(el.id,'operations-strip');}};
  const document={readyState:'complete',querySelector:selector=>selector==='.service-strip'?anchor:null,
    createElement:()=>new Element(),getElementById:id=>elements.get(id)||null};
  const window={document,crypto:{randomUUID:()=> 'dom-uuid'},
    UpbitVendors:{icons:{Pause:true},createIcons:opts=>{assert.ok(opts.icons.Pause);icons++;}},
    setInterval:fn=>{intervals.push(fn);return intervals.length;},clearInterval:()=>{},addEventListener:()=>{},
    fetch:async(url,opts)=>{
      requests.push({url,opts});
      return {ok:true,json:async()=>url==='/api/operations'?payload():{ok:true,control:payload('stopped').control}};
    }};
  const source=fs.readFileSync(require.resolve('./operations.js'),'utf8');
  vm.runInNewContext(source,{window,AbortController,Intl,Date:class extends Date {static now(){return NOW;}},
    setTimeout:c.schedule,clearTimeout:c.cancel});
  for(let i=0;i<8;i++) await Promise.resolve();
  return {elements,requests,intervals,icons,focused:()=>focused,$:id=>elements.get('ops-'+id)};
}
test('기존 vendor로 Lucide 생성, 상태 렌더, 확인 취소는 POST하지 않음', async () => {
  const ui=await mounted();
  assert.equal(ui.icons,1);
  assert.equal(ui.$('pause').disabled,false);
  assert.equal(ui.$('resume').disabled,true);
  assert.equal(ui.$('training-fill').style.width,'25%');
  ui.$('stop').handlers.click(); assert.equal(ui.$('dialog').open,true);
  assert.equal(ui.focused(),'ops-cancel');
  ui.$('cancel').handlers.click(); assert.equal(ui.$('dialog').open,false);
  assert.equal(ui.requests.filter(r=>r.opts.method==='POST').length,0);
  assert.equal(ui.focused(),'ops-stop');
});
test('명시적 중지 확인만 POST하고 종료 후 모든 제어 비활성', async () => {
  const ui=await mounted(); ui.$('stop').handlers.click(); ui.$('confirm').handlers.click();
  for(let i=0;i<8;i++) await Promise.resolve();
  const post=ui.requests.filter(r=>r.opts.method==='POST');
  assert.equal(post.length,1); assert.equal(JSON.parse(post[0].opts.body).confirm,true);
  assert.equal(ui.$('resume').disabled,true);
});
