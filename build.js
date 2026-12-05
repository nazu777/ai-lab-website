const fs = require('fs');
const path = require('path');

const programsDir = path.join(__dirname, 'programs');
const outputFile = path.join(__dirname, 'index.html');

function escapeHtml(text) {
  return text
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function build() {
  if (!fs.existsSync(programsDir)) {
    fs.mkdirSync(programsDir, { recursive: true });
  }

  const files = fs
    .readdirSync(programsDir)
    .filter((file) => {
      const fullPath = path.join(programsDir, file);
      return fs.statSync(fullPath).isFile() && !file.startsWith('.');
    })
    .sort((a, b) => a.localeCompare(b, undefined, { numeric: true }));

  const tocItems = files
    .map((file, index) => {
      const id = `program-${index + 1}`;
      return `    <li><a href="#${id}">${escapeHtml(file)}</a> <button type="button" onclick="copyProgram('${id}-code', this)">Copy</button></li>`;
    })
    .join('\n');

  const programSections = files
    .map((file, index) => {
      const id = `program-${index + 1}`;
      const content = fs.readFileSync(path.join(programsDir, file), 'utf8');
      return `  <hr>
  <h2 id="${id}">${index + 1}. ${escapeHtml(file)}</h2>
  <p><button type="button" onclick="copyProgram('${id}-code', this)">Copy</button></p>
  <pre id="${id}-code">${escapeHtml(content)}</pre>
  <p><a href="#top">[Back to top]</a></p>`;
    })
    .join('\n\n');

  const html = `<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
<head>
  <meta http-equiv="Content-Type" content="text/html; charset=utf-8">
  <title>AI Lab Programs</title>
</head>
<body bgcolor="#FFFFFF" text="#000000" link="#0000EE" vlink="#551A8B">
  <a name="top"></a>
  <h1>AI Lab Programs</h1>
  <p>A simple index of lab programs. Add files to the <code>programs/</code> folder and rebuild/deploy to append them here.</p>

  <h2>Table of Contents (${files.length})</h2>
  <ol>
${tocItems || '    <li><em>No programs found in programs/ yet.</em></li>'}
  </ol>

${programSections}

  <hr>
  <p><small>Generated automatically from <code>programs/</code>.</small></p>
  <script>
    function copyProgram(codeId, btn) {
      var text = document.getElementById(codeId).textContent;
      navigator.clipboard.writeText(text).then(function () {
        var orig = btn.textContent;
        btn.textContent = 'Copied!';
        setTimeout(function () { btn.textContent = orig; }, 1500);
      });
    }
  </script>
</body>
</html>
`;

  fs.writeFileSync(outputFile, html, 'utf8');
  console.log(`Built index.html with ${files.length} program(s).`);
}

build();
