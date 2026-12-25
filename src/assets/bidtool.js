(function () {
  var f = document.getElementById("bidtool"); if (!f) return;
  var T = JSON.parse(f.dataset.ui), $ = function (i) { return document.getElementById(i); };
  function val(n) { var e = f.querySelector('input[name="' + n + '"]:checked'); return e ? +e.value : null; }
  function name(n) { return f.querySelector('input[name="' + n + '"]').closest("fieldset").dataset.name; }
  function run() {
    var no = [], left = 0, total = 0, low = 3, qs = [], i, v;
    for (i = 0; i < 5; i++) { v = val("g" + i); if (v === null) left++; else if (v === 0) no.push(name("g" + i)); }
    for (i = 0; i < 7; i++) { v = val("q" + i); if (v === null) left++; else { total += v; qs.push([name("q" + i), v]); low = Math.min(low, v); } }
    var sep = document.documentElement.lang === "ar" ? "\u060C " : ", ";
    var weak = qs.filter(function (q) { return q[1] === low; }).map(function (q) { return q[0]; }).join(sep);
    var d, p;
    if (no.length) { d = T.stop; p = T.stop_p.replace("{g}", no.join(sep)); }
    else if (left) { d = T.left; p = left + " " + T.remain; }
    else if (total >= 15) { d = T.go; p = T.go_p; }
    else if (total >= 11) { d = T.cond; p = T.cond_p.replace("{w}", weak); }
    else { d = T.nob; p = T.nob_p.replace("{w}", weak); }
    $("btD").textContent = d; $("btP").textContent = p; $("btT").textContent = total;
  }
  f.addEventListener("change", run);
  f.addEventListener("reset", function () { setTimeout(run, 0); });
  f.addEventListener("submit", function (e) { e.preventDefault(); });
  run();
})();
