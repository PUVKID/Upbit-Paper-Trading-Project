(function (root) {
  'use strict';
  const finite = value => typeof value === 'number' && Number.isFinite(value) && value >= 0;
  const count = value => finite(value) && Number.isInteger(value);
  const format = value => finite(value) ? value.toLocaleString('ko-KR', {maximumFractionDigits:1}) : '미확인';
  const text = value => typeof value === 'string' && value.trim() ? value : '미확인';
  function time(value) {
    return typeof value === 'string' && /T.*(?:Z|[+-]\d{2}:\d{2})$/.test(value) ? Date.parse(value) : NaN;
  }
  function fresh(value, now) {
    const age = now - time(value);
    return Number.isFinite(age) && age >= -5000 && age <= 10000;
  }
  function duration(seconds) {
    if (!finite(seconds)) return '미확정';
    if (seconds < 60) return seconds === 0 ? '0분' : '1분 미만';
    if (seconds < 3600) return format(seconds / 60) + '분';
    if (seconds < 86400) return format(seconds / 3600) + '시간';
    return format(seconds / 86400) + '일';
  }
  function bytes(value) {
    if (!finite(value)) return '용량 미확인';
    const divisor = value >= 1e12 ? 1e12 : value >= 1e9 ? 1e9 : 1e6;
    const unit = divisor === 1e12 ? 'TB' : divisor === 1e9 ? 'GB' : 'MB';
    return (value > 0 && value / divisor < 0.1 ? '0.1 미만' : format(value / divisor)) + ' ' + unit;
  }
  function speed(value,unit) {
    if (!finite(value) || value === 0) return '속도 미확인';
    if (value >= 1) return format(value) + ' ' + unit + '/초';
    if (value * 60 >= 1) return format(value * 60) + ' ' + unit + '/분';
    if (value * 3600 >= 1) return format(value * 3600) + ' ' + unit + '/시간';
    return (value * 86400 < 0.1 ? '0.1 미만' : format(value * 86400)) + ' ' + unit + '/일';
  }
  function date(value) {
    const ms = time(value);
    return Number.isFinite(ms) ? new Intl.DateTimeFormat('ko-KR', {
      timeZone:'Asia/Seoul', year:'numeric', month:'2-digit', day:'2-digit', hour:'2-digit', minute:'2-digit', hourCycle:'h23'
    }).format(ms) + ' (Asia/Seoul · KST)' : null;
  }
  const labels = {running:'실행 중',paused:'일시정지',stopping:'중지 처리 중',stopped:'중지됨',
    changed:'실행 변경됨',unavailable:'확인 불가',training:'학습 중',collecting:'수집 중',waiting:'대기',
    waiting_data:'자료 대기',waiting_new_data:'새 평가 자료 대기',ready:'초기 목표 달성',idle:'대기',error:'오류',failed:'실패',complete:'완료',completed:'완료'};
  function progressView(value, unit, active, now) {
    const p = value || {};
    const ratio = count(p.done) && count(p.total) && p.total > 0 && p.done <= p.total ? p.done / p.total : null;
    const eligible = active && fresh(p.observed_at, now) && ['running','training','collecting'].includes(p.state) && ratio !== null;
    const eta = eligible && finite(p.eta_seconds) ? duration(p.eta_seconds) : '미확정';
    const range = eligible && finite(p.eta_low_seconds) && finite(p.eta_high_seconds) && p.eta_low_seconds <= p.eta_high_seconds ?
      duration(p.eta_low_seconds) + ' ~ ' + duration(p.eta_high_seconds) : '';
    return {ratio, count:(count(p.done) ? format(p.done) : '미확인') + ' / ' + (count(p.total) && p.total > 0 ? format(p.total) : '미확정') + ' ' + unit +
        (unit === '행' && count(p.accumulated_rows) ? ' · 총 누적 ' + format(p.accumulated_rows) + '행' : ''),
      percent:ratio === null ? '진행률 미확정' : (ratio * 100).toLocaleString('ko-KR',{minimumFractionDigits:1,maximumFractionDigits:1}) + '%',
      eta:'남은 시간 ' + eta + (range ? ' · ' + range : ''),
      end:eligible && finite(p.eta_seconds) && date(p.estimated_end) ? '예상 종료 ' + date(p.estimated_end) : '예상 종료 미확정',
      state:labels[p.state] || text(p.state), reason:text(p.reason),
      rate:speed(p.rate,unit), observed:date(p.observed_at) || '관측 시각 없음'};
  }
  function viewModel(data, {now = Date.now(), failed = false, pending = false} = {}) {
    const p = data || {}, c = p.control || {};
    const stale = !fresh(p.observed_at, now);
    const valid = !stale && !failed && !pending && c.scope === 'whole_service' &&
      typeof c.instance === 'string' && Boolean(c.instance.trim()) && typeof c.token === 'string' && Boolean(c.token);
    const active = !stale && !failed && !pending && c.state === 'running';
    const checkpoint = p.checkpoint || {};
    return {stale, state:labels[c.state] || '확인 불가',
      allowed:{pause:Boolean(valid && c.state === 'running' && c.can_pause === true),
        resume:Boolean(valid && ['paused','error'].includes(c.state) && c.can_resume === true),
        stop:Boolean(valid && ['running','paused','error','stopping'].includes(c.state) && c.can_stop === true)},
      training:progressView(p.progress && p.progress.training, '후보', active, now),
      collection:progressView(p.progress && p.progress.collection, '행', active, now),
      checkpoint:'체크포인트 ' + (checkpoint.state === 'staged' ? '별도 시험 준비' : '미확인') +
        ' · 신규 ' + (count(checkpoint.new_fits) ? format(checkpoint.new_fits) : '미확인') +
        ' · 재사용 ' + (count(checkpoint.reused_fits) ? format(checkpoint.reused_fits) : '미확인') +
        ' · ' + (typeof checkpoint.note === 'string' ? checkpoint.note : '별도 시험 검증 · 현재12차 미적용'),
      bytes:bytes(p.data_bytes), paused:'누적 일시정지 ' + duration(c.paused_seconds),
      controlError:typeof c.error === 'string' ? c.error : '',
      observed:date(p.observed_at) || '관측 시각 없음'};
  }
  // 조회 시작 시 세대 번호를 고정하여 제어 전의 늦은 응답이 제어 결과를 덮지 않게 합니다.
  function createSession({fetcher, now = Date.now, uuid = () => root.crypto.randomUUID(), onChange = () => {}}) {
    let data = null, pending = false, failed = true, error = '', generation = 0;
    const snapshot = () => ({data,pending,failed,error});
    const publish = () => onChange(snapshot());
    const target = () => data && data.control ? {instance:data.control.instance,token:data.control.token} : null;
    const matches = value => value && target() && value.instance === target().instance && value.token === target().token;
    return {snapshot, target, matches, version:() => generation,
      update(value, version = generation) {
        if (pending || version !== generation) return;
        if (!value || !value.control || !value.progress) { this.fail('운영 상태 응답 형식 오류'); return; }
        data = value; failed = false; error = ''; publish();
      },
      fail(message, version = generation) {
        if (pending || version !== generation) return;
        failed = true; error = String(message); publish();
      },
      async act(action, confirmed = false, expected = target()) {
        const view = viewModel(data, {now:now(),failed,pending});
        if (!Object.hasOwn(view.allowed,action) || !view.allowed[action] || !matches(expected) || (action === 'stop' && confirmed !== true)) return false;
        const c = data.control;
        pending = true; generation++; error = ''; publish();
        const controller = new AbortController();
        const timer = setTimeout(() => controller.abort(), 8000);
        try {
          const body = {action,instance:c.instance,token:c.token,request_id:uuid()};
          if (action === 'stop') body.confirm = true;
          const response = await fetcher('/api/control', {method:'POST',credentials:'same-origin',
            headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(body),signal:controller.signal});
          const result = await response.json();
          if (!response.ok || result.ok !== true || !result.control) throw new Error(typeof result.error === 'string' ? result.error : 'HTTP ' + response.status);
          data = {...data,control:result.control};
          return true;
        } catch (cause) {
          failed = true;
          error = cause.name === 'AbortError' ? '제어 응답 시간 초과 · 실제 상태를 다시 확인합니다. 자동 재전송하지 않습니다.' : String(cause.message || cause);
          return false;
        } finally { clearTimeout(timer); pending = false; generation++; publish(); }
      }};
  }
  function createPoller({fetcher, onData, onError, version = () => 0, schedule = setTimeout, cancel = clearTimeout}) {
    let busy = false, disposed = false, timer = null, controller = null;
    async function request() {
      if (disposed || busy) return false;
      if (timer !== null) cancel(timer);
      timer = null; busy = true; const current = version();
      controller = new AbortController();
      const timeout = schedule(() => controller && controller.abort(), 8000);
      try {
        const response = await fetcher('/api/operations', {method:'GET',cache:'no-store',credentials:'same-origin',headers:{Accept:'application/json'},signal:controller.signal});
        if (!response.ok) throw new Error('HTTP ' + response.status);
        const value = await response.json();
        if (!disposed) onData(value,current);
      } catch (cause) {
        if (!disposed) onError(cause.name === 'AbortError' ? '운영 상태 조회 시간 초과' : String(cause.message || cause),current);
      } finally {
        cancel(timeout); busy = false; controller = null;
        if (!disposed) timer = schedule(request,1000);
      }
      return true;
    }
    return {request,dispose() { disposed = true; if (timer !== null) cancel(timer); if (controller) controller.abort(); }};
  }
  const markup = `
    <div class="ops-head"><h2 id="ops-title">서비스 운영</h2><span id="ops-state" role="status">상태 확인 중</span>
      <span id="ops-bytes" class="ops-muted">용량 미확인</span>
      <div class="ops-controls" aria-label="전체 서비스 제어">
        <button id="ops-pause" type="button" title="수집·학습·모의판단 전체 일시정지" disabled><i data-lucide="pause" aria-hidden="true"></i><span>일시정지</span></button>
        <button id="ops-resume" type="button" title="일시정지한 같은 PID 재개" disabled><i data-lucide="play" aria-hidden="true"></i><span>재개</span></button>
        <button id="ops-stop" type="button" title="전체 서비스 중지 확인" disabled><i data-lucide="flag" aria-hidden="true"></i><span>중지</span></button>
      </div>
    </div>
    <div class="ops-progress">
      <div class="ops-stage"><div class="ops-stage-head"><h3>후보 학습</h3><span id="ops-training-state"></span><strong id="ops-training-percent"></strong></div>
        <div id="ops-training-meter" class="ops-meter ops-training" role="progressbar" aria-label="완료 후보 비율" aria-valuemin="0" aria-valuemax="100"><span id="ops-training-fill"></span></div>
        <div class="ops-count" id="ops-training-count"></div><strong class="ops-eta" id="ops-training-eta"></strong><span class="ops-end" id="ops-training-end"></span></div>
      <div class="ops-stage"><div class="ops-stage-head"><h3>자료 수집</h3><span id="ops-collection-state"></span><strong id="ops-collection-percent"></strong></div>
        <div id="ops-collection-meter" class="ops-meter ops-collection" role="progressbar" aria-label="수집 행 비율" aria-valuemin="0" aria-valuemax="100"><span id="ops-collection-fill"></span></div>
        <div class="ops-count" id="ops-collection-count"></div><strong class="ops-eta" id="ops-collection-eta"></strong><span class="ops-end" id="ops-collection-end"></span></div>
    </div>
    <p id="ops-error" class="ops-error" role="alert" hidden></p>
    <details class="ops-details"><summary>운영 근거 · 제어 범위 · 복구</summary>
      <p>제어 범위는 자료 수집·학습·모의판단 전체 서비스입니다. 실제 주문은 없으며 강제 매도를 수행하지 않습니다. 재개는 일시정지한 같은 PID에만 적용됩니다. 종료한 PID는 재개할 수 없으며 재시작 버튼은 제공하지 않습니다.</p>
      <p>완료 후보 수는 부스팅 라운드 진행률이 아닙니다. 무기한 수집·모의판단에는 전체 분모나 종료 ETA가 없습니다. 유한 작업의 예상 시간은 서버의 실제 관측 속도를 사용하며 확정 종료를 보장하지 않습니다. 일시정지 시간은 활성 처리시간에서 제외합니다.</p>
      <dl class="ops-facts"><div><dt>학습 근거</dt><dd id="ops-training-reason"></dd></div><div><dt>수집 근거</dt><dd id="ops-collection-reason"></dd></div><div><dt>일시정지</dt><dd id="ops-paused"></dd></div><div><dt>상태 관측</dt><dd id="ops-observed"></dd></div><div><dt>복구 체크포인트</dt><dd id="ops-checkpoint"></dd></div></dl>
      <p>조회는 1초 간격이며 이전 응답 후 다음 조회를 예약합니다. 조회 실패 또는 10초 초과 자료에서는 제어와 과거 ETA를 숨깁니다. 제어 응답이 불확실하면 상태만 다시 조회하고 명령을 자동 재전송하지 않습니다.</p>
    </details>
    <dialog id="ops-dialog" aria-labelledby="ops-dialog-title" aria-describedby="ops-dialog-description"><h2 id="ops-dialog-title">전체 서비스를 중지할까요?</h2>
      <p id="ops-dialog-description">자료 수집·학습·모의판단 전체를 중지합니다. 미완료 작업은 손실될 수 있습니다. 실제 주문이나 강제 매도는 수행하지 않습니다. 종료한 PID는 재개할 수 없으며 현재 12차에는 복구 체크포인트가 적용되지 않았습니다.</p>
      <p id="ops-dialog-status" role="status"></p><div class="ops-dialog-actions"><button id="ops-cancel" type="button" autofocus>취소</button><button id="ops-confirm" type="button"><i data-lucide="flag" aria-hidden="true"></i>전체 중지</button></div>
    </dialog>`;
  function applyReferenceLayout(doc) {
    if (doc.getElementById('ops-banner')) return false;
    const rail=doc.querySelector('.rail'), main=doc.querySelector('main');
    const brand=doc.querySelector('.brand'), tools=doc.querySelector('.tools');
    if (!rail || !main || !brand || !tools) return false;
    const banner=doc.createElement('header'); banner.id='ops-banner';
    const inner=doc.createElement('div'); inner.className='ops-banner-inner';
    inner.append(brand,tools); banner.append(inner);
    const shell=doc.createElement('div'); shell.className='ops-workspace';
    doc.body.append(banner,shell); shell.append(rail,main);
    return true;
  }
  function boot() {
    const doc = root.document;
    const anchor = doc.querySelector('.service-strip');
    if (!anchor || doc.getElementById('operations-strip')) return null;
    const strip = doc.createElement('section');
    strip.id = 'operations-strip'; strip.className = 'ops-strip'; strip.setAttribute('aria-labelledby','ops-title');
    strip.innerHTML = markup; anchor.insertAdjacentElement('afterend',strip);
    applyReferenceLayout(doc);
    const $ = id => doc.getElementById('ops-' + id);
    const put = (id,value) => { $(id).textContent = value; };
    const dialog = $('dialog'); let confirmationTarget = null;
    function render(state) {
      const v = viewModel(state.data, {failed:state.failed,pending:state.pending});
      put('state',state.pending ? '제어 처리 중' : state.failed ? '조회 실패 · 제어 잠금' : v.stale ? '오래된 자료 · 제어 잠금' : v.state);
      strip.dataset.unavailable = String(state.failed || v.stale);
      strip.setAttribute('aria-busy',String(state.pending));
      put('bytes',v.bytes); put('paused',v.paused); put('observed',v.observed); put('checkpoint',v.checkpoint);
      for (const key of ['training','collection']) {
        const p = v[key];
        for (const field of ['state','percent','count','eta','end']) put(key + '-' + field,p[field]);
        put(key + '-reason',p.reason + ' · ' + p.rate + ' · ' + p.observed);
        const meter = $(key + '-meter'); meter.dataset.unknown = String(p.ratio === null);
        $(key + '-fill').style.width = (p.ratio === null ? 0 : p.ratio * 100) + '%';
        meter.setAttribute('aria-valuetext',p.percent + ' · ' + p.count);
        if (p.ratio === null) meter.removeAttribute('aria-valuenow');
        else meter.setAttribute('aria-valuenow',String(p.ratio * 100));
      }
      for (const action of ['pause','resume','stop']) $(action).disabled = !v.allowed[action];
      $('confirm').disabled = !v.allowed.stop || !session.matches(confirmationTarget);
      if (dialog.open) put('dialog-status',$('confirm').disabled ? '상태 또는 대상이 변경되어 중지할 수 없습니다. 취소 후 최신 상태를 확인해 주세요.' : '');
      const error = state.error || v.controlError;
      $('error').hidden = !error; put('error',error);
    }
    const session = createSession({fetcher:root.fetch.bind(root),onChange:render});
    const poller = createPoller({fetcher:root.fetch.bind(root),version:session.version,
      onData:(value,version) => session.update(value,version),onError:(message,version) => session.fail(message,version)});
    async function act(action,confirmed,target) {
      await session.act(action,confirmed,target);
      poller.request();
    }
    $('pause').addEventListener('click',() => act('pause'));
    $('resume').addEventListener('click',() => act('resume'));
    $('stop').addEventListener('click',() => {
      if (!viewModel(session.snapshot().data,session.snapshot()).allowed.stop) return;
      confirmationTarget = session.target(); render(session.snapshot());
      dialog.showModal(); $('cancel').focus();
    });
    const close = () => { dialog.close(); confirmationTarget = null; $('stop').focus(); };
    $('cancel').addEventListener('click',close);
    dialog.addEventListener('cancel',event => { event.preventDefault(); close(); });
    $('confirm').addEventListener('click',() => { const target = confirmationTarget; close(); act('stop',true,target); });
    const vendors = root.UpbitVendors;
    if (vendors && vendors.createIcons) vendors.createIcons({icons:vendors.icons});
    render(session.snapshot()); poller.request();
    const freshnessTimer = root.setInterval(() => render(session.snapshot()),1000);
    const dispose = () => { poller.dispose(); root.clearInterval(freshnessTimer); };
    root.addEventListener('pagehide',dispose,{once:true});
    root.addEventListener('pageshow',event => { if (event.persisted) root.location.reload(); });
    return {session,poller,dispose};
  }
  const api = {duration,bytes,viewModel,createSession,createPoller,markup,applyReferenceLayout,boot};
  if (typeof module === 'object' && module.exports) module.exports = api;
  else if (root.document) {
    if (root.document.readyState === 'loading') root.document.addEventListener('DOMContentLoaded',boot,{once:true});
    else boot();
  }
})(typeof window !== 'undefined' ? window : globalThis);
