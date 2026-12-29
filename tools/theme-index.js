// Wraps the family index page (genealogy site/index.html) in this site's look: header with the
// menu, hussar skin (charging-hussars banner), favicon and footer. Used by the genealogy publish job (public copy)
// and by the local genealogy server (live copy at /genealogy/).
//   theme(html, { skin: 'hussar.css' })  skin = path of theme/hussar.css as seen from the page
module.exports = function theme(html, { skin = 'hussar.css' } = {}) {
  let h = html;
  if (h.includes('class="top"')) return h; // already themed
  h = h.replace(/<link rel="stylesheet" href="style.css">/, `$&\n  <link rel="stylesheet" href="../css/header.css">\n  <link rel="stylesheet" href="${skin}">\n  <link rel="icon" href="../img/favicon.svg" type="image/svg+xml">`);
  h = h.replace(/<title>[^<]*<\/title>/, '<title>Genealogy</title>');
  h = h.replace(/<body>/, `<body>
  <header class="top">
    <div class="wrap">
      <a class="brand" href="../index.html"><img src="../img/favicon.svg" alt=""><span>Genealogy</span></a>
      <button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
      <nav class="nav" id="nav">
        <a href="../index.html">Home</a>
        <a href="./" aria-current="page">Genealogy</a>
        <a href="../soldiers/">Soldiers</a>
        <a href="../about.html">About Me</a>
      </nav>
    </div>
  </header>`);
  h = h.replace(/<\/body>/, `  <footer class="foot"></footer>\n  <script src="../js/site.js"></script>\n</body>`);
  return h;
};
