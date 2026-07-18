function resetDiagram(){
  document.querySelectorAll('.node').forEach(n => n.classList.remove('active'));
  document.querySelectorAll('.edge').forEach(e => e.classList.remove('active'));
  document.querySelectorAll('.edge-label').forEach(e => e.classList.remove('active'));
}

function highlightPath(trace){
  resetDiagram();
  document.getElementById('node-q0').classList.add('active');

  trace.forEach(s => {
    const nodeEl = document.getElementById('node-' + s.to);
    if(nodeEl) nodeEl.classList.add('active');

    let edgeId;
    if(s.to === 'trap'){
      edgeId = s.from === 'q0' ? 'edge-q0-trap' : 'edge-qn-trap';
    } else if(s.from === 'q6' && s.to === 'q6'){
      edgeId = 'edge-q6-q6';
    } else if(s.from === 'trap'){
      edgeId = 'edge-trap-trap';
    } else {
      edgeId = 'edge-' + s.from + '-' + s.to;
    }
    const edgeEl = document.getElementById(edgeId);
    if(edgeEl) edgeEl.classList.add('active');
  });
}

function renderTrace(trace){
  const wrap = document.getElementById('traceWrap');
  if(trace.length === 0){
    wrap.innerHTML = '<p class="empty-note">Belum ada karakter diproses.</p>';
    return;
  }
  const rows = trace.map((s, i) => `
    <tr>
      <td>${i + 1}</td>
      <td>"${s.ch}"</td>
      <td>${s.type}</td>
      <td class="${s.to === 'trap' ? 'trap' : 'state'}">${s.from} &rarr; ${s.to}</td>
    </tr>
  `).join('');
  wrap.innerHTML = `
    <table>
      <thead><tr><th>#</th><th>Karakter</th><th>Jenis</th><th>Transisi</th></tr></thead>
      <tbody>${rows}</tbody>
    </table>
  `;
}

function renderVerdict(data){
  const badge = document.getElementById('badge');
  const reason = document.getElementById('reason');

  if(data.verdict === 'idle'){
    badge.className = 'badge idle';
    badge.textContent = 'MENUNGGU INPUT';
  } else if(data.verdict === 'diterima'){
    badge.className = 'badge accept';
    badge.textContent = 'DITERIMA';
  } else {
    badge.className = 'badge reject';
    badge.textContent = 'DITOLAK';
  }
  reason.textContent = data.reason;
}

let debounceTimer = null;

async function validate(username){
  const res = await fetch('/api/validate?username=' + encodeURIComponent(username));
  const data = await res.json();
  highlightPath(data.trace);
  renderTrace(data.trace);
  renderVerdict(data);
}

document.getElementById('usernameInput').addEventListener('input', (e) => {
  const username = e.target.value;
  clearTimeout(debounceTimer);
  debounceTimer = setTimeout(() => validate(username), 120);
});
