// reads a JSON list of formulas on stdin, writes the list of SVG strings. Needs: npm i mathjax-full@3
const {mathjax}=require('mathjax-full/js/mathjax.js'),{TeX}=require('mathjax-full/js/input/tex.js'),{SVG}=require('mathjax-full/js/output/svg.js'),
 {liteAdaptor}=require('mathjax-full/js/adaptors/liteAdaptor.js'),{RegisterHTMLHandler}=require('mathjax-full/js/handlers/html.js'),{AllPackages}=require('mathjax-full/js/input/tex/AllPackages.js');
const ad=liteAdaptor();RegisterHTMLHandler(ad);const doc=mathjax.document('',{InputJax:new TeX({packages:AllPackages}),OutputJax:new SVG({fontCache:'none'})});
const L=JSON.parse(require('fs').readFileSync(0,'utf8'));
console.log(JSON.stringify(L.map(t=>ad.innerHTML(doc.convert(t,{display:true})))));
