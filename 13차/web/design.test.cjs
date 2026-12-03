'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const css = fs.readFileSync(require('node:path').join(__dirname, 'operations.css'), 'utf8');
const op = require('./operations.js');

test('unified reference sets explicit typography, both themes and compact hierarchy', () => {
  assert.match(css, /--font-family-body:\s*"NanumGothic"/);
  assert.match(css, /--color-background-body:\s*#f2f5fa/);
  assert.match(css, /--color-background-body:\s*#111923/);
  assert.match(css, /font-size:\s*25px/);
  assert.match(css, /line-height:\s*1\.55/);
});
test('visual changes keep distinct actual progress and accessible narrow layout', () => {
  assert.match(css, /#4168d6,\s*#9271c5/);
  assert.match(css, /#547ee3,\s*#80cbe8/);
  assert.match(css, /max-width:\s*900px/);
  assert.match(css, /max-width:\s*520px/);
  assert.match(css, /position:\s*sticky/);
  assert.match(css, /prefers-reduced-motion/);
});
test('reference layout reuses live controls and navigation without cloning or data requests', () => {
  const nodes={};
  class Element {
    constructor() { this.children=[]; }
    append(...items) { this.children.push(...items); }
    set id(value) { this.name=value; nodes[value]=this; }
  }
  const parts=Object.fromEntries(['.rail','main','.brand','.tools'].map(key=>[key,new Element()]));
  const doc={body:new Element(),getElementById:id=>nodes[id],querySelector:key=>parts[key],createElement:()=>new Element()};
  assert.equal(op.applyReferenceLayout(doc),true);
  assert.deepEqual(nodes['ops-banner'].children[0].children,[parts['.brand'],parts['.tools']]);
  assert.deepEqual(doc.body.children[1].children,[parts['.rail'],parts.main]);
  assert.equal(op.applyReferenceLayout(doc),false);
  assert.equal(op.applyReferenceLayout({...doc,getElementById:()=>null,querySelector:()=>null}),false);
});
