const FALLBACK_EXAMPLES = {
  english: 'Professor Maria Lopez visited Stanford University in California. The researchers were developing intelligent systems that help students learn modern languages.',
  burmese: 'ဒေါ်အောင်ဆန်းစုကြည် ရန်ကုန်တက္ကသိုလ်တွင် စာသင်ယူခဲ့သည်။ ကျောင်းသားများသည် မနက်ဖြန် စာကြည့်တိုက်သို့ သွားကြမယ်။'
};

const state = {
  language: 'english',
  examples: FALLBACK_EXAMPLES,
  result: null
};

const pipelineStages = [
  ['Tokenization', 'sky'],
  ['POS tagging', 'teal'],
  ['Morphology', 'emerald'],
  ['Stopwords', 'amber'],
  ['Chunking', 'violet'],
  ['NER', 'rose'],
  ['WordNet', 'indigo']
];

const features = [
  {
    id: 'morphology',
    title: 'Morphological Analysis',
    short: 'Morphology',
    color: 'emerald',
    description: 'Inspect word structure, roots or root candidates, stems, lemmas, syllables, and grammatical morphemes.'
  },
  {
    id: 'tokenization',
    title: 'Tokenization',
    short: 'Tokens',
    color: 'sky',
    description: 'Break text into sentences, word tokens, and syllable tokens where the language requires syllable segmentation.'
  },
  {
    id: 'pos',
    title: 'POS Tagging',
    short: 'POS tags',
    color: 'teal',
    description: 'Assign grammatical categories such as noun, verb, proper noun, particle, postposition, or punctuation.'
  },
  {
    id: 'stopwords',
    title: 'Stopword Removal',
    short: 'Stopwords',
    color: 'amber',
    description: 'Separate frequent function words and particles from content-bearing tokens.'
  },
  {
    id: 'chunking',
    title: 'Chunking',
    short: 'Chunks',
    color: 'violet',
    description: 'Group tokens into noun phrases, verb phrases, and postpositional phrases.'
  },
  {
    id: 'ner',
    title: 'Named Entity Recognition',
    short: 'NER',
    color: 'rose',
    description: 'Find and classify names of people, organizations, universities, towns, and geopolitical places.'
  },
  {
    id: 'wordnet',
    title: 'WordNet / Semantic Relations',
    short: 'WordNet',
    color: 'indigo',
    description: 'Inspect word senses, definitions, examples, synonyms, antonyms, hypernyms, hyponyms, and educational Burmese semantic mappings.'
  }
];

const colorMap = {
  sky: {
    badge: 'border-sky-300/30 bg-sky-300/10 text-sky-100',
    text: 'text-sky-200',
    dot: 'bg-sky-300',
    soft: 'bg-sky-300/10',
    border: 'border-sky-300/25'
  },
  teal: {
    badge: 'border-teal-300/30 bg-teal-300/10 text-teal-100',
    text: 'text-teal-200',
    dot: 'bg-teal-300',
    soft: 'bg-teal-300/10',
    border: 'border-teal-300/25'
  },
  emerald: {
    badge: 'border-emerald-300/30 bg-emerald-300/10 text-emerald-100',
    text: 'text-emerald-200',
    dot: 'bg-emerald-300',
    soft: 'bg-emerald-300/10',
    border: 'border-emerald-300/25'
  },
  amber: {
    badge: 'border-amber-300/30 bg-amber-300/10 text-amber-100',
    text: 'text-amber-200',
    dot: 'bg-amber-300',
    soft: 'bg-amber-300/10',
    border: 'border-amber-300/25'
  },
  violet: {
    badge: 'border-violet-300/30 bg-violet-300/10 text-violet-100',
    text: 'text-violet-200',
    dot: 'bg-violet-300',
    soft: 'bg-violet-300/10',
    border: 'border-violet-300/25'
  },
  rose: {
    badge: 'border-rose-300/30 bg-rose-300/10 text-rose-100',
    text: 'text-rose-200',
    dot: 'bg-rose-300',
    soft: 'bg-rose-300/10',
    border: 'border-rose-300/25'
  },
  indigo: {
    badge: 'border-indigo-300/30 bg-indigo-300/10 text-indigo-100',
    text: 'text-indigo-200',
    dot: 'bg-indigo-300',
    soft: 'bg-indigo-300/10',
    border: 'border-indigo-300/25'
  }
};

const entityColors = ['#e11d48', '#2563eb', '#0d9488', '#7c3aed', '#ea580c', '#059669', '#c026d3'];

const $ = (id) => document.getElementById(id);

function escapeHtml(value) {
  return String(value == null ? '' : value)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#039;');
}

function chipList(items, className = '') {
  if (!items || !items.length) return '<p class="text-sm text-slate-500">No items found.</p>';
  return `<div>${items.map((item) => `<span class="chip ${className}">${escapeHtml(item)}</span>`).join('')}</div>`;
}

function showToast(message, type = 'success') {
  const toast = $('toast');
  toast.textContent = message;
  toast.className = type === 'error'
    ? 'fixed bottom-5 right-5 z-50 rounded-2xl border border-red-300/30 bg-red-950/90 px-4 py-3 text-sm font-bold text-red-100 shadow-card'
    : 'fixed bottom-5 right-5 z-50 rounded-2xl border border-emerald-300/30 bg-emerald-950/90 px-4 py-3 text-sm font-bold text-emerald-100 shadow-card';
  clearTimeout(showToast.timer);
  showToast.timer = setTimeout(() => toast.classList.add('hidden'), 2800);
}

function renderPipelineStrip() {
  $('pipelineStrip').innerHTML = pipelineStages.map(([label, color], index) => {
    const c = colorMap[color];
    const arrow = index < pipelineStages.length - 1 ? '<span class="hidden text-slate-600 sm:inline">→</span>' : '';
    return `
      <div class="flex items-center gap-2 rounded-full border ${c.border} ${c.soft} px-4 py-2">
        <span class="h-2 w-2 rounded-full ${c.dot}"></span>
        <span class="text-xs font-extrabold uppercase tracking-wide ${c.text}">${index + 1}. ${label}</span>
      </div>${arrow}`;
  }).join('');
}

function updateLanguageButtons() {
  document.querySelectorAll('[data-language-button]').forEach((button) => {
    const active = button.dataset.languageButton === state.language;
    button.className = active
      ? 'language-button rounded-full bg-gradient-to-r from-sky-400 to-teal-300 px-3 py-2 text-slate-950 transition'
      : 'language-button rounded-full px-3 py-2 text-slate-400 transition hover:text-white';
  });
}

function updateCharCount() {
  $('charCount').textContent = $('inputText').value.length;
}

function setLanguage(language, loadExample = true) {
  state.language = language;
  if (loadExample) $('inputText').value = state.examples[language];
  updateLanguageButtons();
  updateCharCount();
}

function setLoading(isLoading) {
  $('analyzeButton').disabled = isLoading;
  $('analyzeButton').querySelector('.button-label').textContent = isLoading ? 'Analyzing...' : 'Run linguistic analysis';
  $('analyzeButton').querySelector('.button-spinner').classList.toggle('hidden', !isLoading);
  $('analysisStatus').classList.toggle('hidden', !isLoading);
}

async function analyze() {
  const text = $('inputText').value.trim();
  if (!text) {
    showToast('Please enter text before running the analysis.', 'error');
    return;
  }

  setLoading(true);
  try {
    const response = await fetch('/api/analyze', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text, language: state.language })
    });
    const payload = await response.json();
    if (!response.ok) throw new Error(payload.detail || 'Analysis request failed');
    state.result = payload;
    renderResult(payload);
    $('emptyState').classList.add('hidden');
    $('results').classList.remove('hidden');
    $('downloadJsonTop').disabled = false;
    setTimeout(() => $('results').scrollIntoView({ behavior: 'smooth', block: 'start' }), 80);
  } catch (error) {
    showToast(error.message, 'error');
  } finally {
    setLoading(false);
  }
}

function renderResult(result) {
  renderMetrics(result);
  renderNotes(result);
  renderAnnotatedText(result);
  renderFeatureNav();
  $('featureSections').innerHTML = features.map((feature) => renderFeature(feature, result)).join('');
}

function renderMetrics(result) {
  const summary = result.summary;
  const metrics = [
    ['Sentences', summary.sentence_count, 'sky'],
    ['Word tokens', summary.word_token_count, 'teal'],
    ['Syllables', summary.syllable_count, 'emerald'],
    ['Stopwords', summary.stopword_count, 'amber'],
    ['Chunks', summary.chunk_count, 'violet'],
    ['Entities', summary.entity_count, 'rose'],
    ['WordNet terms', summary.wordnet_entry_count || 0, 'indigo']
  ];
  $('metrics').innerHTML = metrics.map(([label, value, color]) => {
    const c = colorMap[color];
    return `
      <div class="rounded-2xl border ${c.border} ${c.soft} p-4">
        <p class="text-3xl font-black text-white">${escapeHtml(value)}</p>
        <p class="mt-1 text-xs font-bold uppercase tracking-wide ${c.text}">${label}</p>
      </div>`;
  }).join('');
}

function renderNotes(result) {
  const notes = result.notes || [];
  $('engineNotes').innerHTML = `
    <div class="rounded-2xl border border-white/10 bg-white/[.04] px-4 py-3 text-sm text-slate-300">
      <span class="font-extrabold text-white">Engine:</span> ${escapeHtml(result.engine)}
    </div>
    ${notes.map((note) => `
      <div class="rounded-2xl border border-amber-300/20 bg-amber-300/10 px-4 py-3 text-sm leading-6 text-amber-100">
        ${escapeHtml(note)}
      </div>`).join('')}`;
}

function colorForEntity(label) {
  let hash = 0;
  for (const char of label) hash = (hash * 31 + char.charCodeAt(0)) >>> 0;
  return entityColors[hash % entityColors.length];
}

function annotatedHtml(text, entities) {
  const usable = (entities || [])
    .filter((entity) => Number.isInteger(entity.start_char) && Number.isInteger(entity.end_char))
    .sort((a, b) => a.start_char - b.start_char);
  if (!usable.length) return escapeHtml(text);

  const parts = [];
  let cursor = 0;
  for (const entity of usable) {
    if (entity.start_char < cursor) continue;
    parts.push(escapeHtml(text.slice(cursor, entity.start_char)));
    const label = escapeHtml(entity.label);
    const color = colorForEntity(entity.label);
    parts.push(`<span class="entity-highlight" style="background:${color}">${escapeHtml(text.slice(entity.start_char, entity.end_char))}<small>${label}</small></span>`);
    cursor = entity.end_char;
  }
  parts.push(escapeHtml(text.slice(cursor)));
  return parts.join('');
}

function renderAnnotatedText(result) {
  $('languageBadge').textContent = result.language_label;
  $('annotatedText').innerHTML = annotatedHtml(result.input_text, result.named_entity_recognition);
}

function renderFeatureNav() {
  $('featureNav').innerHTML = features.map((feature) => {
    const c = colorMap[feature.color];
    return `
      <a href="#section-${feature.id}" class="rounded-xl border ${c.border} ${c.soft} px-3 py-2 text-xs font-extrabold ${c.text} transition hover:scale-[1.02]">
        ${feature.short}
      </a>`;
  }).join('');
}

function sectionShell(feature, inner, extraClass = '') {
  const c = colorMap[feature.color];
  return `
    <section id="section-${feature.id}" class="result-section rounded-[1.7rem] border ${c.border} bg-panel p-5 shadow-card backdrop-blur-xl ${extraClass}">
      <div class="mb-5 flex flex-wrap items-start justify-between gap-3">
        <div>
          <div class="mb-3 inline-flex rounded-full border ${c.badge} px-3 py-1 text-xs font-extrabold uppercase tracking-wide">${feature.title}</div>
          <p class="max-w-3xl text-sm leading-6 text-slate-400">${feature.description}</p>
        </div>
      </div>
      ${inner}
    </section>`;
}

function renderFeature(feature, result) {
  const renderers = {
    morphology: renderMorphology,
    tokenization: renderTokenization,
    pos: renderPos,
    stopwords: renderStopwords,
    chunking: renderChunking,
    ner: renderNer,
    wordnet: renderWordnet
  };
  return sectionShell(feature, renderers[feature.id](result));
}

function renderTokenization(result) {
  const tokenization = result.tokenization;
  return `
    <div class="grid gap-5 lg:grid-cols-2">
      <div class="rounded-2xl bg-slate-950/50 p-5">
        <h4 class="mb-3 text-sm font-extrabold uppercase tracking-wide text-slate-300">Sentences</h4>
        <div class="space-y-3">
          ${tokenization.sentences.map((sentence, index) => `
            <div class="rounded-xl border border-white/10 bg-white/[.04] p-3 text-sm leading-7 text-slate-200">
              <span class="mr-2 font-black text-sky-200">${index + 1}</span>${escapeHtml(sentence)}
            </div>`).join('')}
        </div>
      </div>
      <div class="space-y-5">
        <div class="rounded-2xl bg-slate-950/50 p-5">
          <h4 class="mb-3 text-sm font-extrabold uppercase tracking-wide text-slate-300">${escapeHtml(tokenization.word_label)}</h4>
          ${chipList(tokenization.words, 'chip-strong')}
        </div>
        <div class="rounded-2xl bg-slate-950/50 p-5">
          <h4 class="mb-3 text-sm font-extrabold uppercase tracking-wide text-slate-300">${escapeHtml(tokenization.syllable_label)}</h4>
          ${chipList(tokenization.syllables)}
        </div>
      </div>
    </div>`;
}

function renderPos(result) {
  const rows = result.pos_tagging || [];
  const visible = rows.slice(0, 260);
  return `
    <div class="table-shell">
      <table>
        <thead><tr><th>Token</th><th>POS tag</th><th>Description</th></tr></thead>
        <tbody>
          ${visible.map((row) => `
            <tr>
              <td class="font-bold">${escapeHtml(row.token)}</td>
              <td><span class="rounded-full border border-teal-300/30 bg-teal-300/10 px-2.5 py-1 text-xs font-black text-teal-100">${escapeHtml(row.tag)}</span></td>
              <td class="text-slate-400">${escapeHtml(row.description)}</td>
            </tr>`).join('')}
        </tbody>
      </table>
    </div>
    ${rows.length > visible.length ? `<p class="mt-3 text-xs text-slate-500">Showing ${visible.length} of ${rows.length} rows.</p>` : ''}`;
}

function renderMorphology(result) {
  const rows = result.morphological_analysis || [];
  return `
    <div class="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
      ${rows.map((row) => `
        <article class="rounded-2xl border border-white/10 bg-slate-950/50 p-4 transition hover:border-emerald-300/30 hover:bg-emerald-300/5">
          <div class="flex items-start justify-between gap-3">
            <h4 class="break-all text-lg font-black text-white">${escapeHtml(row.token)}</h4>
            <span class="rounded-full border border-emerald-300/30 bg-emerald-300/10 px-2 py-1 text-[.68rem] font-black uppercase tracking-wide text-emerald-100">${escapeHtml(row.kind || (row.changed ? 'changed' : 'unchanged'))}</span>
          </div>
          <div class="mt-4 rounded-xl bg-white/[.04] p-3">
            <p class="text-xs uppercase tracking-wide text-slate-500">Structure</p>
            <p class="mt-1 break-words font-mono text-sm leading-6 text-emerald-100">${escapeHtml(row.structure)}</p>
          </div>
          <div class="mt-3 grid grid-cols-2 gap-3 text-sm">
            <div class="rounded-xl bg-white/[.04] p-3">
              <p class="text-xs uppercase tracking-wide text-slate-500">Root / base</p>
              <p class="mt-1 font-bold text-white">${escapeHtml(row.root)}</p>
            </div>
            <div class="rounded-xl bg-white/[.04] p-3">
              <p class="text-xs uppercase tracking-wide text-slate-500">Stem / lemma</p>
              <p class="mt-1 font-bold text-white">${escapeHtml(row.stem || row.lemma || row.root)}</p>
            </div>
          </div>
          ${row.syllables ? `<div class="mt-3">${chipList(row.syllables)}</div>` : ''}
          ${row.morphemes && row.morphemes.length ? `
            <div class="mt-3 space-y-2">
              ${row.morphemes.map((m) => `<div class="rounded-xl border border-white/10 bg-white/[.04] px-3 py-2 text-xs text-slate-300"><strong class="text-emerald-100">${escapeHtml(m.morpheme)}</strong> — ${escapeHtml(m.role)}</div>`).join('')}
            </div>` : ''}
          <p class="mt-3 text-xs leading-5 text-slate-500">${escapeHtml(row.note || '')}</p>
        </article>`).join('')}
    </div>`;
}

function renderStopwords(result) {
  const data = result.stopword_removal;
  const kept = data.kept_tokens.length;
  const removed = data.removed_stopwords.length;
  const total = Math.max(1, kept + removed);
  const keptPct = Math.round((kept / total) * 100);
  return `
    <div class="mb-5 rounded-2xl bg-slate-950/50 p-5">
      <div class="mb-3 flex justify-between text-xs font-bold uppercase tracking-wide text-slate-400">
        <span>Kept ${keptPct}%</span><span>Removed ${100 - keptPct}%</span>
      </div>
      <div class="flex h-4 overflow-hidden rounded-full bg-white/5">
        <div class="bg-gradient-to-r from-teal-300 to-emerald-300" style="width:${keptPct}%"></div>
        <div class="bg-gradient-to-r from-amber-300 to-orange-400" style="width:${100 - keptPct}%"></div>
      </div>
    </div>
    <div class="grid gap-5 lg:grid-cols-2">
      <div class="rounded-2xl border border-emerald-300/20 bg-emerald-300/5 p-5">
        <h4 class="mb-3 text-sm font-extrabold uppercase tracking-wide text-emerald-100">Kept content tokens</h4>
        ${chipList(data.kept_tokens, 'chip-strong')}
      </div>
      <div class="rounded-2xl border border-amber-300/20 bg-amber-300/5 p-5">
        <h4 class="mb-3 text-sm font-extrabold uppercase tracking-wide text-amber-100">Removed stopwords / particles</h4>
        ${chipList(data.removed_stopwords, 'chip-removed')}
      </div>
    </div>`;
}

function renderChunking(result) {
  const chunks = result.chunking.chunks || [];
  return `
    <div class="mb-5 rounded-2xl bg-slate-950/50 p-4">
      <p class="text-xs uppercase tracking-wide text-slate-500">Grouping rule</p>
      <p class="mt-1 font-mono text-sm text-violet-100">${escapeHtml(result.chunking.grammar || 'Rule-based phrase grouping')}</p>
    </div>
    <div class="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
      ${chunks.map((chunk) => `
        <article class="rounded-2xl border border-white/10 bg-slate-950/50 p-4 transition hover:border-violet-300/30 hover:bg-violet-300/5">
          <div class="flex items-center justify-between gap-3">
            <span class="rounded-full border border-violet-300/30 bg-violet-300/10 px-2.5 py-1 text-xs font-black text-violet-100">${escapeHtml(chunk.type)}</span>
            <span class="text-xs text-slate-500">tokens ${escapeHtml(chunk.start)}–${escapeHtml(chunk.end)}</span>
          </div>
          <h4 class="mt-4 break-words text-lg font-black leading-8 text-white">${escapeHtml(chunk.text)}</h4>
          <div class="mt-3">${chipList(chunk.tokens)}</div>
          <div class="mt-3 flex flex-wrap gap-2">
            ${(chunk.pos_tags || []).map((tag) => `<span class="rounded-full bg-white/5 px-2 py-1 text-[.68rem] font-bold text-slate-400">${escapeHtml(tag)}</span>`).join('')}
          </div>
        </article>`).join('')}
    </div>
    <details class="mt-5 rounded-2xl border border-white/10 bg-slate-950/50 p-4">
      <summary class="cursor-pointer text-sm font-bold text-slate-300">Show detailed tree / span representation</summary>
      <pre class="mt-3 overflow-auto rounded-xl bg-black/30 p-4 text-xs leading-6 text-slate-300">${escapeHtml(result.chunking.tree || '')}</pre>
    </details>`;
}

function renderNer(result) {
  const entities = result.named_entity_recognition || [];
  if (!entities.length) {
    return '<div class="rounded-2xl border border-dashed border-white/15 bg-white/[.03] p-8 text-center text-sm text-slate-400">No named entities were detected in this text.</div>';
  }
  return `
    <div class="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
      ${entities.map((entity) => `
        <article class="rounded-2xl border border-white/10 bg-slate-950/50 p-4">
          <span class="entity-highlight" style="background:${colorForEntity(entity.label)}">${escapeHtml(entity.text)}<small>${escapeHtml(entity.label)}</small></span>
          <p class="mt-4 text-sm leading-6 text-slate-300">${escapeHtml(entity.description)}</p>
          <div class="mt-3 grid grid-cols-2 gap-2 text-xs text-slate-500">
            <div class="rounded-lg bg-white/[.04] p-2">token ${escapeHtml(entity.start_token)}–${escapeHtml(entity.end_token)}</div>
            <div class="rounded-lg bg-white/[.04] p-2">char ${entity.start_char == null ? '—' : entity.start_char}–${entity.end_char == null ? '—' : entity.end_char}</div>
          </div>
        </article>`).join('')}
    </div>
    <div class="table-shell mt-5">
      <table>
        <thead><tr><th>Entity</th><th>Label</th><th>Meaning</th><th>Attributes</th></tr></thead>
        <tbody>
          ${entities.map((entity) => `
            <tr>
              <td class="font-bold">${escapeHtml(entity.text)}</td>
              <td>${escapeHtml(entity.label)}</td>
              <td>${escapeHtml(entity.description)}</td>
              <td class="font-mono text-xs text-slate-500">${escapeHtml(JSON.stringify(entity.attributes || {}))}</td>
            </tr>`).join('')}
        </tbody>
      </table>
    </div>`;
}

function relationLabels(items) {
  if (!items || !items.length) return '<span class="text-xs text-slate-500">None shown</span>';
  return items.map((item) => {
    const label = typeof item === 'string' ? item : item.label;
    return `<span class="rounded-full border border-white/10 bg-white/[.04] px-2 py-1 text-[.68rem] font-bold text-slate-300">${escapeHtml(label)}</span>`;
  }).join(' ');
}

function renderWordnet(result) {
  const data = result.wordnet || {};
  const entries = data.entries || [];
  const coverage = data.coverage || {};
  const notes = data.notes || [];
  const unmapped = coverage.unmapped_content_terms || [];

  if (!entries.length) {
    return '<div class="rounded-2xl border border-dashed border-white/15 bg-white/[.03] p-8 text-center text-sm text-slate-400">No WordNet or semantic entries were found for this text.</div>';
  }

  return `
    <div class="mb-5 grid gap-3 md:grid-cols-3">
      <div class="rounded-2xl border border-indigo-300/20 bg-indigo-300/5 p-4">
        <p class="text-2xl font-black text-white">${escapeHtml(coverage.covered_terms || 0)}</p>
        <p class="text-xs font-bold uppercase tracking-wide text-indigo-200">covered terms</p>
      </div>
      <div class="rounded-2xl border border-white/10 bg-white/[.04] p-4">
        <p class="text-2xl font-black text-white">${escapeHtml(coverage.candidate_terms || coverage.mapped_burmese_terms || entries.length)}</p>
        <p class="text-xs font-bold uppercase tracking-wide text-slate-400">lookup candidates</p>
      </div>
      <div class="rounded-2xl border border-white/10 bg-white/[.04] p-4">
        <p class="text-2xl font-black text-white">${escapeHtml(coverage.content_terms || entries.length)}</p>
        <p class="text-xs font-bold uppercase tracking-wide text-slate-400">content terms</p>
      </div>
    </div>
    ${notes.length ? `<div class="mb-5 space-y-2">${notes.map((note) => `<div class="rounded-xl border border-amber-300/20 bg-amber-300/10 px-3 py-2 text-xs leading-5 text-amber-100">${escapeHtml(note)}</div>`).join('')}</div>` : ''}
    <div class="grid gap-4 xl:grid-cols-2">
      ${entries.map((entry) => {
        const synsets = entry.synsets || [];
        const visibleSynsets = synsets.slice(0, 2);
        const statusClass = entry.status === 'covered'
          ? 'border-indigo-300/30 bg-indigo-300/10 text-indigo-100'
          : 'border-amber-300/30 bg-amber-300/10 text-amber-100';
        return `
        <article class="rounded-2xl border border-white/10 bg-slate-950/50 p-4 transition hover:border-indigo-300/30 hover:bg-indigo-300/5">
          <div class="flex flex-wrap items-start justify-between gap-3">
            <div>
              <h4 class="break-all text-xl font-black text-white">${escapeHtml(entry.term)}</h4>
              <p class="mt-1 text-xs uppercase tracking-wide text-slate-500">lookup: ${escapeHtml(entry.lookup_term)} · ${escapeHtml(entry.pos)}</p>
            </div>
            <span class="rounded-full border ${statusClass} px-2.5 py-1 text-[.68rem] font-black uppercase tracking-wide">${escapeHtml(entry.status)}</span>
          </div>
          ${entry.semantic_category ? `
            <div class="mt-3 rounded-xl border border-white/10 bg-white/[.04] p-3 text-xs leading-5 text-slate-300">
              <span class="font-black text-indigo-100">${escapeHtml(entry.semantic_category)}</span>
              ${entry.burmese_note ? ` — ${escapeHtml(entry.burmese_note)}` : ''}
              ${entry.lookup_mode ? `<div class="mt-1 text-slate-500">${escapeHtml(entry.lookup_mode)}</div>` : ''}
            </div>` : ''}
          ${entry.related_terms && entry.related_terms.length ? `<div class="mt-3"><p class="mb-2 text-xs font-bold uppercase tracking-wide text-slate-500">Related Burmese terms</p>${chipList(entry.related_terms)}</div>` : ''}
          ${synsets.length ? `
            <div class="mt-4 space-y-3">
              ${visibleSynsets.map((synset) => `
                <div class="rounded-xl border border-white/10 bg-white/[.035] p-3">
                  <div class="flex flex-wrap items-center gap-2">
                    <span class="rounded-full bg-indigo-300/10 px-2 py-1 font-mono text-[.68rem] font-bold text-indigo-100">${escapeHtml(synset.name)}</span>
                    <span class="text-xs font-bold uppercase text-slate-500">${escapeHtml(synset.pos)}</span>
                  </div>
                  <p class="mt-2 text-sm leading-6 text-slate-200">${escapeHtml(synset.definition)}</p>
                  ${synset.examples && synset.examples.length ? `<p class="mt-2 text-xs italic leading-5 text-slate-400">Example: ${escapeHtml(synset.examples[0])}</p>` : ''}
                  <div class="mt-3 grid gap-3 md:grid-cols-2">
                    <div><p class="mb-1 text-[.68rem] font-bold uppercase tracking-wide text-slate-500">Synonyms</p><div class="flex flex-wrap gap-1.5">${relationLabels(synset.synonyms)}</div></div>
                    <div><p class="mb-1 text-[.68rem] font-bold uppercase tracking-wide text-slate-500">Antonyms</p><div class="flex flex-wrap gap-1.5">${relationLabels(synset.antonyms)}</div></div>
                    <div><p class="mb-1 text-[.68rem] font-bold uppercase tracking-wide text-slate-500">Hypernyms</p><div class="flex flex-wrap gap-1.5">${relationLabels(synset.hypernyms)}</div></div>
                    <div><p class="mb-1 text-[.68rem] font-bold uppercase tracking-wide text-slate-500">Hyponyms</p><div class="flex flex-wrap gap-1.5">${relationLabels(synset.hyponyms)}</div></div>
                  </div>
                </div>`).join('')}
              ${synsets.length > visibleSynsets.length ? `<p class="text-xs text-slate-500">Showing ${visibleSynsets.length} of ${synsets.length} returned senses for this entry.</p>` : ''}
            </div>` : '<p class="mt-4 rounded-xl border border-dashed border-white/15 bg-white/[.03] p-4 text-sm text-slate-400">No matching WordNet sense was found for this lookup term.</p>'}
        </article>`;
      }).join('')}
    </div>
    ${unmapped.length ? `
      <details class="mt-5 rounded-2xl border border-white/10 bg-slate-950/50 p-4">
        <summary class="cursor-pointer text-sm font-bold text-slate-300">Unmapped content terms (${unmapped.length})</summary>
        <div class="mt-3">${chipList(unmapped)}</div>
      </details>` : ''}`;
}

function downloadJson() {
  if (!state.result) return;
  const blob = new Blob([JSON.stringify(state.result, null, 2)], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = `${state.result.language}_nlp_analysis.json`;
  link.click();
  URL.revokeObjectURL(url);
}

async function copyJson() {
  if (!state.result) return;
  await navigator.clipboard.writeText(JSON.stringify(state.result, null, 2));
  showToast('JSON copied to clipboard.');
}

async function loadExamples() {
  try {
    const response = await fetch('/api/examples');
    if (response.ok) state.examples = await response.json();
  } catch (_) {
    state.examples = FALLBACK_EXAMPLES;
  }
  setLanguage('english', true);
}

function bindEvents() {
  document.querySelectorAll('[data-language-button]').forEach((button) => {
    button.addEventListener('click', () => setLanguage(button.dataset.languageButton, true));
  });
  $('inputText').addEventListener('input', updateCharCount);
  $('loadExample').addEventListener('click', () => setLanguage(state.language, true));
  $('clearText').addEventListener('click', () => {
    $('inputText').value = '';
    updateCharCount();
    $('inputText').focus();
  });
  $('analyzeButton').addEventListener('click', analyze);
  $('downloadJson').addEventListener('click', downloadJson);
  $('downloadJsonTop').addEventListener('click', downloadJson);
  $('copyJson').addEventListener('click', copyJson);
  $('inputText').addEventListener('keydown', (event) => {
    if ((event.ctrlKey || event.metaKey) && event.key === 'Enter') analyze();
  });
}

renderPipelineStrip();
bindEvents();
loadExamples();
