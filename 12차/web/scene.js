(function (root) {
  'use strict';
  // 유효한 실측 점만 좌표로 변환하며 보간 표본은 만들지 않습니다.
  function chartCoordinates(points) {
    const valid = points.filter(p => Number.isFinite(p.time) && Number.isFinite(p.value));
    if (valid.length < 2) return null;
    const first = valid[0].time, last = valid[valid.length - 1].time;
    if (last <= first) return null;
    const values = valid.map(p => p.value);
    const min = Math.min(...values), max = Math.max(...values);
    return valid.map(p => [((p.time - first) / (last - first)) * 1.9 - .95,
      max > min ? ((p.value - min) / (max - min)) * 1.5 - .75 : 0, 0]);
  }
  function createChart(canvas, onUnavailable) {
    const THREE = root.UpbitVendors && root.UpbitVendors.THREE;
    if (!THREE) { onUnavailable('차트 라이브러리 사용 불가'); return null; }
    let renderer;
    try { renderer = new THREE.WebGLRenderer({canvas, alpha:true, antialias:true}); }
    catch (error) { onUnavailable('WebGL 사용 불가 · 수치는 본문에서 확인'); return null; }
    const scene = new THREE.Scene();
    const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, .1, 10);
    camera.position.z = 2;
    let line = null, lost = false;
    renderer.setPixelRatio(Math.min(root.devicePixelRatio || 1, 2));
    renderer.setClearColor(0x000000, 0);
    function draw() {
      if (lost) return;
      const width = canvas.clientWidth, height = canvas.clientHeight;
      if (!width || !height) return;
      renderer.setSize(width, height, false);
      if (line) line.material.color.set(root.getComputedStyle(canvas).getPropertyValue('--chart').trim() || '#087e59');
      renderer.render(scene, camera);
    }
    function clear() {
      if (!line) return;
      scene.remove(line); line.geometry.dispose(); line.material.dispose(); line = null;
    }
    const observer = new root.ResizeObserver(draw);
    observer.observe(canvas);
    const theme = new root.MutationObserver(draw);
    theme.observe(root.document.documentElement, {attributes:true, attributeFilter:['data-theme']});
    function contextLost(event) { event.preventDefault(); lost = true; onUnavailable('WebGL 연결 중단 · 수치는 본문에서 확인'); }
    canvas.addEventListener('webglcontextlost', contextLost);
    return {
      update(points) {
        clear();
        if (lost) return false;
        const coords = chartCoordinates(points);
        if (coords) {
          const geometry = new THREE.BufferGeometry().setFromPoints(coords.map(p => new THREE.Vector3(...p)));
          line = new THREE.Line(geometry, new THREE.LineBasicMaterial({color:0x087e59}));
          scene.add(line);
        }
        draw(); return Boolean(coords);
      },
      resize:draw,
      dispose() { observer.disconnect(); theme.disconnect(); clear(); canvas.removeEventListener('webglcontextlost', contextLost); renderer.dispose(); }
    };
  }
  root.Revision12Scene = {chartCoordinates, createChart};
  if (typeof module !== 'undefined') module.exports = {chartCoordinates};
})(typeof window !== 'undefined' ? window : globalThis);
