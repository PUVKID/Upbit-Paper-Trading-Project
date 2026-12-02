(function (root) {
  'use strict';
  const UNKNOWN = '확인 불가';
  const COINS = ['BTC', 'ETH', 'SOL', 'XRP', 'DOGE'];
  const numeric = value => typeof value === 'number' && Number.isFinite(value);
  const number = value => numeric(value) ? value : null;
  const object = value => value && typeof value === 'object' && !Array.isArray(value) ? value : {};
  const list = value => Array.isArray(value) ? value.filter(v => v && typeof v === 'object' && !Array.isArray(v)) : null;
  const textValue = value => typeof value === 'string' && value.trim() ? value : UNKNOWN;
  const format = (value, digits = 0) => numeric(value) ? value.toLocaleString('ko-KR', {maximumFractionDigits:digits}) : UNKNOWN;
  const money = value => numeric(value) ? format(value) + '원' : UNKNOWN;
  const percent = value => numeric(value) ? format(value * 100, 1) + '%' : UNKNOWN;
  function timestamp(value) {
    if (typeof value !== 'string' || !/^\d{4}-\d{2}-\d{2}T.*(?:Z|[+-]\d{2}:\d{2})$/.test(value)) return null;
    const ms = Date.parse(value);
    return Number.isFinite(ms) ? ms : null;
  }
  function freshness(value, now = Date.now()) {
    const time = timestamp(value);
    if (time === null) return {kind:'missing', label:'시각 없음'};
    const age = now - time;
    if (age < -5000) return {kind:'future', label:'미래 시각 · 시계 확인'};
    if (age > 15000) return {kind:'stale', label:'오래된 자료 · ' + format(Math.floor(age / 1000)) + '초 전'};
    return {kind:'fresh', label:'최근 관측 · ' + format(Math.max(0, Math.floor(age / 1000))) + '초 전'};
  }
  function progress(done, total) {
    const valid = numeric(done) && numeric(total) && Number.isInteger(done) && Number.isInteger(total) && done >= 0 && total > 0 && done <= total;
    return {done:number(done), total:number(total), ratio:valid ? done / total : null};
  }
  function normalize(payload) {
    if (!payload || payload.revision !== 12) throw new Error('상태 계약 불일치: revision=12 필요');
    return {updated_at:payload.updated_at, collection:object(payload.collection), training:object(payload.training),
      paper:object(payload.paper), markets:list(payload.markets), errors:Array.isArray(payload.errors) ? payload.errors.filter(e => typeof e === 'string') : null,
      service_stale:typeof payload.service_stale === 'boolean' ? payload.service_stale : null,
      service_age_seconds:number(payload.service_age_seconds), active_model:payload.active_model};
  }
  function equitySeries(curve) {
    const unique = new Map();
    for (const point of list(curve) || []) {
      const time = timestamp(point.time);
      if (time !== null && numeric(point.equity) && point.equity >= 0) unique.set(time, {time,value:point.equity});
    }
    return [...unique.values()].sort((a,b) => a.time-b.time).slice(-500);
  }
  function metricValue(key, value) {
    if (['return','stress_return','drawdown','directional_accuracy'].includes(key)) return percent(value);
    return numeric(value) ? format(value, 8) : typeof value === 'string' ? value : typeof value === 'boolean' ? String(value) : UNKNOWN;
  }
  function scalarMetricRows(metrics) {
    const names = {return:'수익률',stress_return:'비용 스트레스 수익률',drawdown:'최대 낙폭',directional_accuracy:'방향 정확도',trades:'완료 거래 수',samples:'평가표본'};
    return Object.entries(object(metrics))
      .filter(([key,value]) => key !== 'curve' && (value === null || ['number','string','boolean'].includes(typeof value)))
      .map(([key,value]) => [Object.hasOwn(names,key) ? names[key] : key, metricValue(key,value)]);
  }
  function stateLabel(state, section, accepted) {
    if (section === 'training' && accepted === false && ['complete','completed'].includes(state)) return '연구 완료';
    const states = {running:'실행 중', checked_once:'1회 판단 완료', collecting:'수집 중', training:'학습 중', ready:'준비됨', idle:'대기', waiting:'대기', waiting_model:'검증 모델 대기', waiting_data:'자료 대기', waiting_new_data:'새 자료 대기', not_started:'미시작', starting:'시작 중', risk_halt:'위험 한도 · 신규 진입 중단', stopped:'중지', error:'오류', failed:'실패', complete:'완료', completed:'완료'};
    return Object.hasOwn(states,state) ? states[state] : textValue(state);
  }
  function addObservation(history, key, value, stamp) {
    const time = timestamp(stamp);
    if (!numeric(value) || time === null) return;
    const points = history[key] || (history[key] = []);
    const last = points[points.length - 1];
    if (last && time < last.time) return;
    if (last && time === last.time) { last.value = value; return; }
    points.push({time, value});
    if (points.length > 240) points.shift();
  }
  function filteredTrades(trades, market, side) {
    return (trades || []).filter(t => (market === 'all' || t.market === market) && (side === 'all' || t.side === side));
  }
  // 완료 뒤 다음 요청을 예약하여 느린 응답과 수동 조회도 겹치지 않게 합니다.
  function createPoller({fetcher, onData, onState, schedule = setTimeout, cancel = clearTimeout, now = Date.now}) {
    let enabled = true, busy = false, failures = 0, timer = null, controller = null, disposed = false;
    function clearTimer() { if (timer !== null) cancel(timer); timer = null; }
    async function request() {
      if (disposed || busy) return false;
      clearTimer(); busy = true; controller = new AbortController();
      onState({kind:'loading', failures});
      const timeout = schedule(() => controller && controller.abort(), 8000);
      try {
        const response = await fetcher('/api/status', {method:'GET', cache:'no-store', headers:{Accept:'application/json'}, signal:controller.signal});
        if (!response.ok) throw new Error('HTTP ' + response.status);
        const data = normalize(await response.json());
        if (disposed) return false;
        onData(data, now()); failures = 0;
        onState({kind:'success', failures});
      } catch (error) {
        if (disposed) return false;
        failures += 1;
        onState({kind:'error', failures, message:error.name === 'AbortError' ? '상태 조회 시간 초과 (8초)' : String(error.message || error), delay:Math.min(30000, 1000 * 2 ** Math.min(failures, 5))});
      } finally {
        cancel(timeout); busy = false; controller = null;
        if (enabled && !disposed) timer = schedule(request, failures ? Math.min(30000, 1000 * 2 ** Math.min(failures, 5)) : 1000);
      }
      return true;
    }
    return {request, setEnabled(value) { enabled = Boolean(value); clearTimer(); if (enabled) request(); },
      dispose() { disposed = true; enabled = false; clearTimer(); if (controller) controller.abort(); },
      inspect:() => ({enabled, busy, failures})};
  }
  function boot() {
    const doc = root.document, $ = id => doc.getElementById(id);
    let data = null, network = {kind:'loading'}, chart = null, chartFailure = null;
    const history = Object.create(null);
    const put = (id, value) => { $(id).textContent = value; };
    const at = value => timestamp(value) === null ? '관측 시각 없음' : new Date(value).toLocaleString('ko-KR', {timeZone:'Asia/Seoul', hour12:false});
    function signed(id, value, formatter) {
      put(id, formatter(value)); $(id).className = numeric(value) ? value > 0 ? 'positive' : value < 0 ? 'negative' : '' : '';
    }
    function meter(id, ratio, label) {
      const element = $(id);
      element.dataset.unavailable = String(ratio === null);
      element.firstElementChild.style.width = (ratio === null ? 0 : Math.min(100, Math.max(0, ratio * 100))) + '%';
      if (ratio === null) element.removeAttribute('aria-valuenow');
      else element.setAttribute('aria-valuenow', String(Math.min(100, Math.max(0, ratio * 100))));
      element.setAttribute('aria-valuetext', label);
    }
    function renderProgress(prefix, done, total, unit) {
      const p = progress(done, total);
      put(prefix + '-percent', p.ratio === null ? '진행률 확인 불가' : percent(p.ratio));
      put(prefix + '-count', format(p.done) + ' / ' + format(p.total) + ' ' + unit);
      const note = p.ratio === null ? '유효한 완료량·전체량 없음' : format(p.done) + ' / ' + format(p.total) + ' ' + unit + ' 완료';
      put(prefix + '-progress-note', note); meter(prefix + '-meter', p.ratio, note);
    }
    function rows(id, records, columns, empty) {
      const body = $(id); body.replaceChildren();
      if (!records || !records.length) {
        const tr = doc.createElement('tr'), td = doc.createElement('td');
        td.colSpan = columns.length; td.textContent = empty; tr.append(td); body.append(tr); return;
      }
      const fragment = doc.createDocumentFragment();
      records.forEach(record => {
        const tr = doc.createElement('tr');
        columns.forEach(column => { const td = doc.createElement('td'); td.textContent = column(record); tr.append(td); });
        fragment.append(tr);
      });
      body.append(fragment);
    }
    function renderTrades() {
      const trades = data ? list(data.paper.trades) : null;
      const filtered = filteredTrades(trades, $('trade-market').value, $('trade-side').value);
      const shown = filtered.slice(-200).reverse();
      put('trade-scope', trades ? '수신 ' + format(trades.length) + '건 · 조건 일치 ' + format(filtered.length) + '건 · 최근 ' + format(shown.length) + '건 표시' : '체결 목록 확인 불가');
      rows('trade-rows', shown, [t => at(t.time), t => textValue(t.market), t => ({buy:'매수',sell:'매도'})[t.side] || textValue(t.side), t => format(t.price, 8), t => format(t.quantity, 8), t => format(t.fee, 8), t => textValue(t.reason)], trades ? '조건에 맞는 체결 기록 없음' : '체결 목록 확인 불가');
      const decisions = data ? list(data.paper.decisions) : null;
      put('decision-scope', decisions ? '수신 ' + format(decisions.length) + '건 · 최근 ' + format(Math.min(200, decisions.length)) + '건 표시' : '판단 목록 확인 불가');
      rows('decision-rows', decisions && decisions.slice(-200).reverse(), [d => at(d.time), d => textValue(d.market), d => ({buy:'매수',sell:'매도',hold:'관망',wait:'대기'})[d.action] || textValue(d.action), d => textValue(d.reason)], decisions ? '운용 판단 기록 없음' : '판단 목록 확인 불가');
    }
    function renderChart() {
      const key = $('chart-source').value;
      const curve = key === 'equity' && data ? equitySeries(data.paper.curve) : [];
      const points = curve.length ? curve : history[key] || [];
      const label = key === 'equity' ? '평가자산' : key.replace('KRW-', '');
      put('chart-title', label + ' 추이');
      $('equity-chart').setAttribute('aria-label', '실측 ' + label + ' 시계열');
      put('chart-start', points.length ? at(new Date(points[0].time).toISOString()) : '시작 시각 없음');
      put('chart-end', points.length ? at(new Date(points[points.length - 1].time).toISOString()) : '종료 시각 없음');
      const values = points.map(p => p.value);
      const scope = curve.length ? '서버 계좌 이력' : '화면 수신 관측';
      put('chart-summary', points.length ? scope + ' ' + points.length + '개 · 최저 ' + format(Math.min(...values), 8) + ' / 최고 ' + format(Math.max(...values), 8) + ' KRW' + (curve.length ? '' : ' · 과거 이력 미제공') : '이 화면을 연 뒤 수신한 기록 · 과거 이력 미제공');
      const drawn = chart && chart.update(points);
      $('chart-empty').hidden = Boolean(drawn) && !chartFailure;
      put('chart-empty', chartFailure || '서로 다른 시각의 실측 기록 2개 이상 필요');
    }
    function renderFreshness() {
      const now = Date.now(), globalAge = freshness(data && data.updated_at, now);
      put('freshness', data ? '상태: ' + globalAge.label + ' · ' + at(data.updated_at) : '상태 시각 확인 불가');
      $('freshness').dataset.stale = String(globalAge.kind !== 'fresh');
      const serviceAge = data && numeric(data.service_age_seconds) && data.service_age_seconds >= 0 ? format(data.service_age_seconds, 1) + '초' : UNKNOWN;
      put('service-freshness', !data || data.service_stale === null ? '서비스 지연 확인 불가' : (data.service_stale ? '서비스 지연 · ' : '서비스 상태 수신 · ') + serviceAge);
      for (const key of ['paper','collection','training']) put(key + '-age', freshness(data && data[key].updated_at, now).label);
      COINS.forEach(coin => {
        const market = data && data.markets && data.markets.find(m => m.market === 'KRW-' + coin);
        put('quote-age-' + coin, freshness(market && market.updated_at, now).label);
      });
      rows('market-rows', data && data.markets, [m => textValue(m.market), m => format(m.price, 8), m => at(m.updated_at), m => freshness(m.updated_at, now).label], data && data.markets ? '수신 시장 없음' : '시세 목록 확인 불가');
      const disabled = !$('auto').checked;
      if (network.kind === 'error') put('connection', '조회 실패 · ' + network.delay / 1000 + '초 후 재시도' + (disabled ? ' 중지' : ''));
      else if (disabled) put('connection', '자동 조회 꺼짐');
      else if (network.kind === 'loading') put('connection', '상태 조회 중');
      else put('connection', '연결됨 · 1초 주기 조회');
      $('connection').dataset.state = disabled ? 'paused' : network.kind;
    }
    function render(next, time) {
      data = next;
      const p = next.paper, t = next.training, c = next.collection;
      put('received', '수신 ' + at(new Date(time).toISOString()));
      put('equity', format(p.equity)); put('cash', money(p.cash)); put('initial-cash', money(p.initial_cash));
      signed('pnl', p.pnl, money);
      signed('return', numeric(p.pnl) && numeric(p.initial_cash) && p.initial_cash > 0 ? p.pnl / p.initial_cash : null, percent);
      put('account-time', '계좌 관측 ' + at(p.updated_at));
      const dd = numeric(p.drawdown) && p.drawdown >= 0 && p.drawdown <= 1 ? p.drawdown : null;
      put('drawdown', percent(dd)); put('risk-detail', percent(dd) + ' / 목표 10%' + (dd !== null && dd >= .1 ? ' · 목표 도달 또는 초과' : ''));
      meter('risk-meter', dd === null ? null : dd / .1, percent(dd) + ' / 목표 10%');
      put('cash-ratio', numeric(p.cash) && numeric(p.equity) && p.equity > 0 && p.cash >= 0 && p.cash <= p.equity ? percent(p.cash / p.equity) : UNKNOWN);
      put('trade-count', list(p.trades) ? format(list(p.trades).length) + '건 수신' : UNKNOWN);
      for (const key of ['paper','collection','training']) put(key + '-state', stateLabel(next[key].state, key, next[key].accepted));
      put('model-state', next.active_model === null ? '검증 모델 대기' : next.active_model && typeof next.active_model === 'object' ? '검증 모델 기록 있음' : UNKNOWN);
      if (p.state === 'running' && next.active_model === null) put('paper-state', '운용 중 · 검증 모델 대기');
      put('learning-state', stateLabel(t.state, 'training', t.accepted)); put('data-state', stateLabel(c.state, 'collection'));
      renderProgress('training', t.step, t.total_steps, '단계'); renderProgress('collection', numeric(c.goal_rows) ? c.goal_rows : c.rows, c.target_rows, '행');
      put('learning-time', at(t.updated_at)); put('data-time', at(c.updated_at));
      $('training-error').hidden = !t.error; put('training-error', typeof t.error === 'string' ? t.error : t.error ? '학습 오류 형식 확인 불가' : '');
      rows('metrics', scalarMetricRows(t.metrics), [m => m[0], m => m[1]], '학습 지표 확인 불가');
      COINS.forEach(coin => {
        const m = next.markets && next.markets.find(item => item.market === 'KRW-' + coin);
        put('quote-price-' + coin, m ? format(m.price, 8) : UNKNOWN);
        if (m && freshness(m.updated_at, time).kind === 'fresh' && numeric(m.price) && m.price > 0) addObservation(history, m.market, m.price, m.updated_at);
      });
      if (freshness(p.updated_at, time).kind === 'fresh' && numeric(p.equity) && p.equity >= 0) addObservation(history, 'equity', p.equity, p.updated_at);
      $('errors').replaceChildren();
      const errors = next.errors === null ? ['서비스 오류 목록 확인 불가'] : next.errors;
      errors.forEach(message => { const li = doc.createElement('li'); li.textContent = message; $('errors').append(li); });
      $('service-errors').hidden = !errors.length;
      renderTrades(); renderChart(); renderFreshness();
    }
    function icons() {
      const vendors = root.UpbitVendors;
      if (vendors && vendors.createIcons) vendors.createIcons({icons:vendors.icons});
    }
    function theme() {
      const dark = doc.documentElement.dataset.theme === 'dark';
      $('theme-toggle').setAttribute('aria-pressed', String(dark));
      $('theme-toggle').setAttribute('aria-label', dark ? '라이트 모드' : '다크 모드');
      $('theme-toggle').title = dark ? '라이트 모드' : '다크 모드';
      $('theme-toggle').replaceChildren(); const icon = doc.createElement('i'); icon.dataset.lucide = dark ? 'sun' : 'moon'; icon.setAttribute('aria-hidden','true'); $('theme-toggle').append(icon); icons();
    }
    $('theme-toggle').addEventListener('click', () => {
      const next = doc.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
      doc.documentElement.dataset.theme = next;
      try { root.localStorage.setItem('upbit-theme', next); } catch (error) { doc.documentElement.dataset.themeStorage = 'unavailable'; }
      theme();
    });
    function navigate() {
      const names = {overview:'자산 현황', learning:'학습', data:'시장 · 자료', trades:'거래 기록'};
      const key = Object.hasOwn(names, root.location.hash.slice(1)) ? root.location.hash.slice(1) : 'overview';
      doc.querySelectorAll('.view').forEach(el => { el.hidden = el.id !== key; });
      doc.querySelectorAll('.view-nav a').forEach(a => { if (a.hash === '#' + key) a.setAttribute('aria-current','page'); else a.removeAttribute('aria-current'); });
      put('page-title', names[key]);
      if (key === 'overview' && chart) chart.resize();
    }
    COINS.forEach(coin => {
      const node = doc.createElement('div'); node.className = 'quote';
      const heading = doc.createElement('div'); heading.className = 'quote-heading';
      const image = doc.createElement('img'); image.src = '/assets/' + coin.toLowerCase() + '.png'; image.alt = ''; image.width = 24; image.height = 24;
      heading.append(image, doc.createTextNode(coin));
      const price = doc.createElement('strong'); price.id = 'quote-price-' + coin; price.textContent = UNKNOWN;
      const age = doc.createElement('small'); age.id = 'quote-age-' + coin; age.textContent = '시각 없음'; node.append(heading, price, age); $('quote-list').append(node);
    });
    if (root.Revision12Scene) chart = root.Revision12Scene.createChart($('equity-chart'), message => { chartFailure = message; put('chart-empty', message); $('chart-empty').hidden = false; });
    else chartFailure = '차트 모듈 사용 불가';
    const poller = createPoller({fetcher:root.fetch.bind(root), onData:render, onState(state) {
      network = state; $('refresh').disabled = state.kind === 'loading';
      if (state.kind !== 'loading') {
        $('request-error').hidden = state.kind !== 'error';
        put('request-error', state.kind === 'error' ? '상태 조회 실패: ' + state.message + '\n마지막 수신값을 유지합니다. 현재 값으로 간주하지 마세요.' : '');
      }
      renderFreshness();
    }});
    $('refresh').addEventListener('click', poller.request);
    $('auto').addEventListener('change', () => { poller.setEnabled($('auto').checked); renderFreshness(); });
    $('chart-source').addEventListener('change', renderChart);
    $('trade-market').addEventListener('change', renderTrades); $('trade-side').addEventListener('change', renderTrades);
    root.addEventListener('hashchange', navigate);
    let ageTimer = null;
    function tick() { renderFreshness(); ageTimer = root.setTimeout(tick, 1000); }
    root.addEventListener('pagehide', () => { poller.dispose(); root.clearTimeout(ageTimer); if (chart) chart.dispose(); }, {once:true});
    // 뒤로 가기 캐시 복원 시 폐기된 요청·차트 대신 화면을 다시 초기화합니다.
    root.addEventListener('pageshow', event => { if (event.persisted) root.location.reload(); });
    theme(); navigate(); renderTrades(); renderChart(); tick(); poller.request();
  }
  const api = {numeric, number, timestamp, freshness, progress, normalize, equitySeries, metricValue, scalarMetricRows, stateLabel, addObservation, filteredTrades, createPoller};
  if (typeof module !== 'undefined') module.exports = api;
  else { root.Revision12UI = api; boot(); }
})(typeof window !== 'undefined' ? window : globalThis);
