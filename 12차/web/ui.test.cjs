// 서버 없이 순수 함수·요청 제어·정적 연결을 검사합니다. 예제 값은 검사 입력 전용입니다.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const ui = require('./app.js');
const {chartCoordinates} = require('./scene.js');
const iso = ms => new Date(ms).toISOString();

function harness(fetcher) {
  const timers = new Map(), states = [], values = [];
  let id = 0;
  const poller = ui.createPoller({fetcher, onData:(...v) => values.push(v), onState:v => states.push(v),
    schedule:(fn, ms) => { timers.set(++id, {fn, ms}); return id; }, cancel:key => timers.delete(key), now:() => 1700000000000});
  return {poller, timers, states, values};
}
const response = data => ({ok:true, json:async () => data});

test('실측 회귀: 지표 곡선 300개 제외 및 평가표본과 주요 스칼라 유지', () => {
  const metrics = {return:.0022786,stress_return:-.00192174,drawdown:.0043499,
    directional_accuracy:.498951,trades:21,samples:300,
    curve:Array.from({length:300},(_,i)=>({time:iso(1700000000000+i*1000),equity:100+i})),
    diagnostic:{device:'cuda:0'},splits:[100,100,100],accepted:false,note:'검사 입력',missing:null};
  const rows=ui.scalarMetricRows(metrics);
  assert.deepEqual(rows,[['수익률','0.2%'],['비용 스트레스 수익률','-0.2%'],['최대 낙폭','0.4%'],
    ['방향 정확도','49.9%'],['완료 거래 수','21'],['평가표본','300'],['accepted','false'],['note','검사 입력'],['missing','확인 불가']]);
  assert.equal(metrics.curve.length,300);
  assert.equal(ui.metricValue('diagnostic',metrics.diagnostic),'확인 불가');
  assert.deepEqual(ui.scalarMetricRows({curve:'잘못된 곡선 형식'}),[]);
  const source=fs.readFileSync(path.join(__dirname,'app.js'),'utf8');
  assert.ok(source.includes("rows('metrics', scalarMetricRows(t.metrics)"));
});

test('범위 수정: 가상계좌 문구와 실제 주문 없음 고지 보존', () => {
  const html=fs.readFileSync(path.join(__dirname,'index.html'),'utf8');
  assert.ok(!html.includes('모의 운용'));
  assert.ok(html.includes('<span>가상계좌</span>'));
  assert.ok(html.includes('현물 가상계좌'));
  assert.ok(html.includes('가상계좌 · 수수료 반영 현물 모의계좌'));
  assert.ok(html.includes('실제 주문 없음'));
});
test('범위 수정: 1회 판단·새 자료 대기·미채택 연구 완료 구분', () => {
  assert.equal(ui.stateLabel('checked_once','paper'),'1회 판단 완료');
  assert.equal(ui.stateLabel('waiting_new_data','training',false),'새 자료 대기');
  assert.equal(ui.stateLabel('complete','training',false),'연구 완료');
  assert.equal(ui.stateLabel('completed','training',false),'연구 완료');
  assert.equal(ui.stateLabel('running','paper'),'실행 중');
  assert.equal(ui.stateLabel('complete','training',true),'완료');
  assert.equal(ui.stateLabel(undefined,'training',false),'확인 불가');
  const source=fs.readFileSync(path.join(__dirname,'app.js'),'utf8');
  assert.ok(source.includes("stateLabel(next[key].state, key, next[key].accepted)"));
  assert.ok(source.includes("stateLabel(t.state, 'training', t.accepted)"));
});

test('누락·문자·무한 값을 숫자 0으로 만들지 않음', () => {
  for (const value of [null, undefined, '', '100', Infinity, NaN, false]) assert.equal(ui.number(value), null);
  assert.equal(ui.number(0), 0);
});
test('신선도: 미제공·오래됨·미래·최근을 구분', () => {
  const now = 1700000000000;
  assert.equal(ui.freshness(null, now).kind, 'missing');
  assert.equal(ui.freshness(iso(now - 15001), now).kind, 'stale');
  assert.equal(ui.freshness(iso(now + 5001), now).kind, 'future');
  assert.equal(ui.freshness(iso(now - 1000), now).kind, 'fresh');
  assert.equal(ui.timestamp('2026-12-02 12:00:00'), null);
});
test('실제 진행 분모 검증과 0%·100%', () => {
  assert.equal(ui.progress(0, 4).ratio, 0);
  assert.equal(ui.progress(4, 4).ratio, 1);
  assert.equal(ui.progress(1, 4).ratio, .25);
  for (const [done, total] of [[0,0],[1,null],[5,4],[-1,4],[1.5,4],['1',4]]) assert.equal(ui.progress(done,total).ratio,null);
});
test('revision12만 수락하고 없는 목록을 빈 성공으로 위장하지 않음', () => {
  assert.throws(() => ui.normalize({revision:11}), /revision=12/);
  assert.throws(() => ui.normalize(null));
  const value = ui.normalize({revision:12});
  assert.equal(value.markets,null); assert.equal(value.errors,null); assert.deepEqual(value.paper,{});
});
test('관측 시각 중복·역전 제거 및 유한값만 수락', () => {
  const h = Object.create(null), start = 1700000000000;
  ui.addObservation(h,'equity',100,iso(start));
  ui.addObservation(h,'equity',110,iso(start));
  ui.addObservation(h,'equity',90,iso(start-1));
  ui.addObservation(h,'equity',null,iso(start+1));
  assert.deepEqual(h.equity,[{time:start,value:110}]);
  for (let i=1;i<=250;i++) ui.addObservation(h,'equity',i,iso(start+i));
  assert.equal(h.equity.length,240); assert.equal(h.equity.at(-1).value,250);
});
test('시장·방향 필터는 DOGE 포함, 원본을 변경하지 않음', () => {
  const trades=[{market:'KRW-DOGE',side:'buy'},{market:'KRW-BTC',side:'sell'}];
  assert.deepEqual(ui.filteredTrades(trades,'KRW-DOGE','buy'),[trades[0]]);
  assert.equal(ui.filteredTrades(trades,'all','sell').length,1); assert.equal(trades.length,2);
});
test('서버 계좌 곡선의 실제 이력 정렬·중복·누락 처리', () => {
  const time=1700000000000;
  assert.deepEqual(ui.equitySeries([{time:iso(time+1000),equity:101},{time:iso(time),equity:100},{time:iso(time),equity:99},{time:iso(time+2000),equity:null}]),[{time,value:99},{time:time+1000,value:101}]);
  assert.deepEqual(ui.equitySeries(null),[]);
});
test('분수 단위 지표를 퍼센트로 표시하고 서비스 누락을 보존', () => {
  assert.equal(ui.metricValue('return',.125),'12.5%');
  assert.equal(ui.metricValue('return',.002278611940946),'0.2%');
  assert.equal(ui.metricValue('stress_return',-.01),'-1%');
  assert.equal(ui.metricValue('drawdown',.02),'2%');
  assert.equal(ui.metricValue('directional_accuracy',.6),'60%');
  assert.equal(ui.metricValue('trades',20),'20');
  const status=ui.normalize({revision:12,active_model:null,service_stale:true,service_age_seconds:35});
  assert.equal(status.active_model,null); assert.equal(status.service_stale,true); assert.equal(status.service_age_seconds,35);
});
test('실측 차트는 2시각 이상 필요, 실제 시간 간격과 값만 좌표화', () => {
  assert.equal(chartCoordinates([]),null);
  assert.equal(chartCoordinates([{time:1,value:100}]),null);
  assert.equal(chartCoordinates([{time:1,value:100},{time:1,value:100}]),null);
  const points=chartCoordinates([{time:0,value:10},{time:2,value:20},{time:10,value:30}]);
  assert.equal(points.length,3); assert.ok(Math.abs(points[1][0] + .57)<1e-10);
  assert.equal(points[0][1],-.75); assert.equal(points[2][1],.75);
  assert.ok(chartCoordinates([{time:1,value:10},{time:2,value:10}]).every(p=>p[1]===0));
});
test('요청 중복 방지·GET 계약·완료 후 1초 예약', async () => {
  let finish, calls=0;
  const h=harness((url,args) => { calls++; assert.equal(url,'/api/status'); assert.equal(args.method,'GET'); assert.equal(args.cache,'no-store'); return new Promise(r=>{finish=r;}); });
  const pending=h.poller.request();
  assert.equal(await h.poller.request(),false); assert.equal(calls,1);
  assert.deepEqual([...h.timers.values()].map(t=>t.ms),[8000]);
  finish(response({revision:12})); await pending;
  assert.deepEqual([...h.timers.values()].map(t=>t.ms),[1000]);
  assert.equal(h.values.length,1); assert.equal(h.states.at(-1).kind,'success'); h.poller.dispose();
});
test('HTTP 오류 지수 백오프 상한, 성공 복구 및 이전 값 유지', async () => {
  let fail=false;
  const h=harness(async()=>fail ? {ok:false,status:503} : response({revision:12}));
  await h.poller.request(); fail=true;
  for(const delay of [2000,4000,8000,16000,30000,30000]) {
    await h.poller.request(); assert.equal(h.states.at(-1).delay,delay);
    assert.deepEqual([...h.timers.values()].map(t=>t.ms),[delay]);
  }
  assert.equal(h.values.length,1); fail=false; await h.poller.request();
  assert.equal(h.poller.inspect().failures,0); assert.equal(h.values.length,2);
  assert.deepEqual([...h.timers.values()].map(t=>t.ms),[1000]); h.poller.dispose();
});
test('잘못된 JSON·계약 응답은 오류로 남김', async () => {
  for(const json of [async()=>{throw new SyntaxError('invalid JSON');},async()=>({revision:11})]) {
    const h=harness(async()=>({ok:true,json})); await h.poller.request();
    assert.equal(h.states.at(-1).kind,'error'); assert.equal(h.values.length,0); h.poller.dispose();
  }
});
test('8초 시간 초과는 abort 후 오류와 재시도 예약', async () => {
  const h=harness((url,args)=>new Promise((resolve,reject)=>args.signal.addEventListener('abort',()=>reject(Object.assign(new Error('abort'),{name:'AbortError'})))));
  const pending=h.poller.request(); [...h.timers.values()].find(t=>t.ms===8000).fn(); await pending;
  assert.match(h.states.at(-1).message,/8초/); assert.equal(h.states.at(-1).kind,'error'); h.poller.dispose();
});
test('자동 조회 중지·수동 1회 조회·폐기 후 예약 없음', async () => {
  const h=harness(async()=>response({revision:12}));
  h.poller.setEnabled(false); await h.poller.request(); assert.equal(h.timers.size,0);
  h.poller.dispose(); assert.equal(await h.poller.request(),false); assert.equal(h.timers.size,0);
});
test('진행 중 폐기는 늦은 응답을 버리고 예약하지 않음', async () => {
  let finish; const h=harness(()=>new Promise(r=>{finish=r;})); const pending=h.poller.request();
  h.poller.dispose(); finish(response({revision:12})); await pending;
  assert.equal(h.values.length,0); assert.equal(h.timers.size,0);
});
test('UTF-8 엄격 디코드·고유 DOM ID·스크립트 참조 연결·이름 제거', () => {
  const decoder=new TextDecoder('utf-8',{fatal:true});
  const files=['index.html','style.css','app.js','scene.js'];
  const texts=Object.fromEntries(files.map(name=>[name,decoder.decode(fs.readFileSync(path.join(__dirname,name)))]));
  const html=texts['index.html'], app=texts['app.js'];
  const ids=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);
  assert.equal(new Set(ids).size,ids.length);
  const dynamic=['quote-price-','quote-age-'];
  for(const match of app.matchAll(/(?:put|\$)\('([^']+)'/g)) if(!dynamic.includes(match[1])) assert.ok(ids.includes(match[1]),match[1]);
  for(const text of Object.values(texts)) { assert.ok(!text.includes('\ufffd')); assert.ok(!text.includes('PUVKID')); }
  for(const asset of ['astryx-official.css','astryx-theme.css','astryx-adapter.css','vendor.bundle.js','scene.js','app.js']) {
    assert.ok(html.includes('/'+asset)); assert.ok(fs.existsSync(path.join(__dirname,asset)));
  }
  assert.ok(!app.includes('innerHTML')); assert.ok(!app.includes('setInterval'));
});
