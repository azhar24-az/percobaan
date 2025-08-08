// preview.js
document.addEventListener('DOMContentLoaded', () => {
  const fileInput = document.getElementById('fileInput');
  const previewArea = document.getElementById('previewArea');
  const fileNameSpan = document.getElementById('fileName');
  const fileMeta = document.getElementById('fileMeta');
  const clearBtn = document.getElementById('clearBtn');

  function clearPreview() {
    previewArea.innerHTML = '<p class="text-muted small">Pilih file CSV untuk melihat tabel preview di sini, atau TXT untuk melihat cuplikan teks.</p>';
    fileMeta.style.display = 'none';
    fileInput.value = '';
  }

  clearBtn?.addEventListener('click', clearPreview);

  fileInput?.addEventListener('change', (e) => {
    const f = e.target.files[0];
    if (!f) { clearPreview(); return; }

    fileMeta.style.display = 'block';
    fileNameSpan.textContent = f.name;

    const reader = new FileReader();
    if (f.name.toLowerCase().endsWith('.csv')) {
      reader.onload = () => {
        const text = reader.result;
        // simple csv -> table (split by lines & commas)
        const lines = text.split(/\r?\n/).filter(Boolean);
        if (lines.length === 0) { previewArea.innerHTML = '<p class="text-muted">CSV kosong</p>'; return; }
        const headers = lines[0].split(',');
        let html = '<div class="table-responsive"><table class="table table-sm table-striped"><thead><tr>';
        headers.forEach(h => html += `<th>${h.trim()}</th>`);
        html += '</tr></thead><tbody>';
        for (let i = 1; i < Math.min(lines.length, 11); i++) {
          const cols = lines[i].split(',');
          html += '<tr>';
          headers.forEach((_, j) => html += `<td>${(cols[j]||'').trim()}</td>`);
          html += '</tr>';
        }
        html += '</tbody></table></div>';
        previewArea.innerHTML = html;
      };
      reader.readAsText(f, 'utf-8');
    } else if (f.name.toLowerCase().endsWith('.txt')) {
      reader.onload = () => {
        const t = reader.result;
        const snippet = t.slice(0, 1500).replace(/\n/g, '<br>');
        previewArea.innerHTML = `<div class="small text-monospace" style="max-height:300px;overflow:auto">${snippet}</div>`;
      };
      reader.readAsText(f, 'utf-8');
    } else {
      previewArea.innerHTML = '<p class="text-muted">Tipe file tidak didukung.</p>';
    }
  });
});
