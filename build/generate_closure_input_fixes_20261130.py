#!/usr/bin/env python3
"""Generate exact compile-time control/layout substitutions; never edit unit files."""
from pathlib import Path
import argparse,hashlib,json
p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,default=Path(__file__).resolve().parents[1]);a=p.parse_args();r=a.repo.resolve()
ledger=r/'evidence/classical/source-update-20261130/CLOSURE_BUILD_INPUT_FIXES.json';d=json.loads(ledger.read_text());rows=d['fixes'];seen=set()
for x in rows:
 b=(r/x['path']).read_bytes();assert len(b)==x['bytes'] and hashlib.sha256(b).hexdigest()==x['sha256'],x['id']
 assert b.decode().splitlines()[x['line']-1]==x['before'],x['id']
 assert (x['path'],x['line']) not in seen;seen.add((x['path'],x['line']))
lua='''-- AI-produced: GPT-6 Astra Pro (OpenAI); ChatGPT Pro mode; effort not separately exposed.
-- Generated from the byte-bound CLOSURE_BUILD_INPUT_FIXES.json; unit files remain unchanged.
local patches = {\n'''
def q(s):return '[=['+s+']=]'
for x in rows:
 lua+='  {id='+q(x['id'])+', suffix='+q(x['path'].replace('source/locale/','/'))+', line='+str(x['line'])+', before='+q(x['before'])+', after='+q(x['after'])+', seen=0, opened=0},\n'
lua+='''}
local function repair(line)
  local filename = tostring(status.filename or ""):gsub("\\\\", "/")
  while filename:find("/[^/]+/%.%./") do filename = filename:gsub("/[^/]+/%.%./", "/") end
  local n = tex.inputlineno
  for _, p in ipairs(patches) do
    if filename:sub(-#p.suffix) == p.suffix then
      if n == 1 then p.opened = p.opened + 1 end
      if n == p.line then
        if line ~= p.before then error("Exact build-input repair mismatch: " .. p.id) end
        p.seen = p.seen + 1
        texio.write_nl("term and log", "OL-CLOSURE-BUILD-FIX=" .. p.id .. ";line=" .. n .. ";filename=" .. filename)
        return p.after
      end
    end
  end
  return line
end
luatexbase.add_to_callback("process_input_buffer", repair, "openlogic.exact.closure.layout.fixes.20261130")
local function finish()
  local count = 0
  for _, p in ipairs(patches) do
    if p.seen ~= p.opened then error("Build-input fix occurrence mismatch: " .. p.id .. "=" .. p.seen .. ";opened=" .. p.opened) end
    count = count + p.seen
  end
  texio.write_nl("term and log", "OL-CLOSURE-BUILD-INPUT-FIXES=PASS;count=" .. count)
end
luatexbase.add_to_callback("stop_run", finish, "openlogic.exact.closure.layout.fixes.finish.20261130")
return patches
'''
(r/'source/locale/ar-classical/open-logic-closure-input-fixes-20261130.lua').write_text(lua)
print(json.dumps({'status':'PASS','exact_line_substitutions':len(rows),'source_files':len(set(x['path'] for x in rows))}))
