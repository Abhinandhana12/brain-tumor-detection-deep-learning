// NEURO·SCAN frontend logic

const dropZone      = document.getElementById('dropZone');
const fileInput     = document.getElementById('fileInput');
const browseBtn     = document.getElementById('browseBtn');
const analyzeBtn    = document.getElementById('analyzeBtn');
const previewImg    = document.getElementById('previewImg');
const viewerEmpty   = document.getElementById('viewerEmpty');
const scanline      = document.getElementById('scanline');
const filenameReadout = document.getElementById('filenameReadout');

const idleState     = document.getElementById('idleState');
const loadingState  = document.getElementById('loadingState');
const resultState   = document.getElementById('resultState');
const loadingSteps  = document.getElementById('loadingSteps');

const verdictBox     = document.getElementById('verdictBox');
const verdictLabel   = document.getElementById('verdictLabel');
const verdictSub     = document.getElementById('verdictSub');
const confidenceValue= document.getElementById('confidenceValue');
const classValue     = document.getElementById('classValue');
const fillTumor      = document.getElementById('fillTumor');
const fillHealthy    = document.getElementById('fillHealthy');
const pctTumor       = document.getElementById('pctTumor');
const pctHealthy     = document.getElementById('pctHealthy');

let selectedFile = null;

// ---------- live clock ----------
function tickClock(){
  const el = document.getElementById('liveClock');
  const now = new Date();
  el.textContent = now.toTimeString().slice(0,8);
}
tickClock();
setInterval(tickClock, 1000);

// ---------- file selection ----------
browseBtn.addEventListener('click', () => fileInput.click());
dropZone.addEventListener('click', (e) => {
  if (e.target === dropZone || e.target === viewerEmpty) fileInput.click();
});

fileInput.addEventListener('change', (e) => {
  if (e.target.files && e.target.files[0]) handleFile(e.target.files[0]);
});

['dragover','dragenter'].forEach(evt => {
  dropZone.addEventListener(evt, (e) => {
    e.preventDefault();
    dropZone.style.borderColor = 'var(--cyan)';
  });
});
['dragleave','drop'].forEach(evt => {
  dropZone.addEventListener(evt, (e) => {
    e.preventDefault();
    dropZone.style.borderColor = '';
  });
});
dropZone.addEventListener('drop', (e) => {
  e.preventDefault();
  if (e.dataTransfer.files && e.dataTransfer.files[0]) handleFile(e.dataTransfer.files[0]);
});

function handleFile(file){
  const validTypes = ['image/png','image/jpeg','image/bmp'];
  if (!validTypes.includes(file.type)){
    filenameReadout.textContent = 'unsupported file type — use JPG, PNG, or BMP';
    return;
  }
  selectedFile = file;
  const reader = new FileReader();
  reader.onload = (e) => {
    previewImg.src = e.target.result;
    previewImg.classList.add('shown');
    viewerEmpty.classList.add('hidden');
  };
  reader.readAsDataURL(file);
  filenameReadout.textContent = file.name;
  analyzeBtn.disabled = false;
  resetReadout();
}

function resetReadout(){
  idleState.classList.remove('hidden');
  loadingState.classList.add('hidden');
  resultState.classList.add('hidden');
}

// ---------- analyze ----------
analyzeBtn.addEventListener('click', async () => {
  if (!selectedFile) return;

  analyzeBtn.disabled = true;
  scanline.classList.add('active');
  idleState.classList.add('hidden');
  resultState.classList.add('hidden');
  loadingState.classList.remove('hidden');

  const steps = [
    'normalizing input tensor…',
    'running convolutional layers…',
    'computing class probabilities…',
    'finalizing readout…'
  ];
  let stepIdx = 0;
  const stepTimer = setInterval(() => {
    stepIdx = (stepIdx + 1) % steps.length;
    loadingSteps.textContent = steps[stepIdx];
  }, 650);

  const formData = new FormData();
  formData.append('scan', selectedFile);

  const minWait = new Promise(res => setTimeout(res, 1400)); // let the scan animation play

  try {
    const [response] = await Promise.all([
      fetch('/predict', { method: 'POST', body: formData }),
      minWait
    ]);
    const data = await response.json();

    clearInterval(stepTimer);
    scanline.classList.remove('active');
    loadingState.classList.add('hidden');
    analyzeBtn.disabled = false;

    if (!response.ok) {
      loadingSteps.textContent = data.error || 'Something went wrong.';
      idleState.classList.remove('hidden');
      return;
    }

    renderResult(data);
  } catch (err) {
    clearInterval(stepTimer);
    scanline.classList.remove('active');
    loadingState.classList.add('hidden');
    idleState.classList.remove('hidden');
    analyzeBtn.disabled = false;
    console.error(err);
  }
});

function renderResult(data){
  resultState.classList.remove('hidden');

  const isTumor = data.label === 'tumor';

  verdictBox.classList.remove('state-tumor','state-clear');
  verdictBox.classList.add(isTumor ? 'state-tumor' : 'state-clear');

  verdictLabel.textContent = isTumor ? 'TUMOR LIKELY' : 'NO TUMOR DETECTED';
  verdictSub.textContent = isTumor
    ? 'The model flagged patterns consistent with a tumor in this scan.'
    : 'The model did not find patterns consistent with a tumor in this scan.';

  classValue.textContent = isTumor ? 'POSITIVE' : 'NEGATIVE';

  animateCount(confidenceValue, data.confidence);

  fillTumor.style.width = data.prob_tumor + '%';
  fillHealthy.style.width = data.prob_no_tumor + '%';
  pctTumor.textContent = data.prob_tumor.toFixed(1) + '%';
  pctHealthy.textContent = data.prob_no_tumor.toFixed(1) + '%';
}

function animateCount(el, target){
  let current = 0;
  const duration = 700;
  const start = performance.now();
  function step(now){
    const progress = Math.min((now - start) / duration, 1);
    current = target * progress;
    el.textContent = current.toFixed(1) + '%';
    if (progress < 1) requestAnimationFrame(step);
  }
  requestAnimationFrame(step);
}
