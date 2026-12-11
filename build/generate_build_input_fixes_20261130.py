#!/usr/bin/env python3
"""Generate exact compile-time control/layout substitutions; never edit unit files."""
from pathlib import Path
import argparse,hashlib,json
p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,default=Path(__file__).resolve().parents[1]);a=p.parse_args();r=a.repo.resolve()
ledger=r/'evidence/classical/source-update-20261130/BUILD_INPUT_FIXES.json';d=json.loads(ledger.read_text());rows=d['fixes'];seen=set()
for x in rows:
 b=(r/x['path']).read_bytes();assert len(b)==x['bytes'] and hashlib.sha256(b).hexdigest()==x['sha256'],x['id']
 assert b.decode().splitlines()[x['line']-1]==x['before'],x['id']
 assert (x['path'],x['line']) not in seen;seen.add((x['path'],x['line']))
lua='''-- AI-produced: GPT-6 Astra Pro (OpenAI); ChatGPT Pro mode; effort not separately exposed.
-- Generated from the byte-bound BUILD_INPUT_FIXES.json; unit files remain unchanged.
local patches = {\n'''
def q(s):return '[=['+s+']=]'
for x in rows:
 lua+='  {id='+q(x['id'])+', suffix='+q(x['path'].replace('source/locale/','/') if x['path'].startswith('source/locale/') else '/'+x['path'].removeprefix('source/'))+', line='+str(x['line'])+', before='+q(x['before'])+', after='+q(x['after'])+', buffer_before='+q(x['before'].rstrip(' '))+', buffer_after='+q(x['after'].rstrip(' '))+', seen=0, opened=0},\n'
lua+='''}
local by_suffix, filename_cache = {}, {}
for _, p in ipairs(patches) do
  if not by_suffix[p.suffix] then by_suffix[p.suffix] = {rows={}, lines={}} end
  local group = by_suffix[p.suffix]
  group.rows[#group.rows+1] = p
  if group.lines[p.line] then error("Duplicate build-input line binding") end
  group.lines[p.line] = p
end
local function repair(line)
  local raw_filename = tostring(status.filename or "")
  local cached = filename_cache[raw_filename]
  if not cached then
    local filename = raw_filename:gsub("\\\\", "/")
    while filename:find("/[^/]+/%.%./") do filename = filename:gsub("/[^/]+/%.%./", "/") end
    cached = {filename=filename, group=false}
    for suffix, group in pairs(by_suffix) do
      if filename:sub(-#suffix) == suffix then
        if cached.group then error("Ambiguous build-input filename binding") end
        cached.group = group
      end
    end
    filename_cache[raw_filename] = cached
  end
  local group = cached.group
  if not group then return line end
  local n = tex.inputlineno
  if n == 1 then
    for _, p in ipairs(group.rows) do p.opened = p.opened + 1 end
  end
  local p = group.lines[n]
  if not p then return line end
  -- LuaTeX removes trailing U+0020 spaces before process_input_buffer, while
  -- preserving tabs. The Python admission above still binds the exact raw
  -- bytes, including trailing spaces; this is the measured engine projection.
  if line ~= p.buffer_before then error("Exact build-input repair mismatch: " .. p.id .. ";actual=" .. string.format("%q", line)) end
  p.seen = p.seen + 1
  texio.write_nl("term and log", "OL-BUILD-FIX=" .. p.id .. ";line=" .. n .. ";filename=" .. cached.filename)
  return p.buffer_after
end
luatexbase.add_to_callback("process_input_buffer", repair, "openlogic.exact.control.layout.fixes.20261130")
local function finish()
  local count = 0
  for _, p in ipairs(patches) do
    if p.seen ~= p.opened then error("Build-input fix occurrence mismatch: " .. p.id .. "=" .. p.seen .. ";opened=" .. p.opened) end
    count = count + p.seen
  end
  texio.write_nl("term and log", "OL-BUILD-INPUT-FIXES=PASS;count=" .. count)
end
luatexbase.add_to_callback("stop_run", finish, "openlogic.exact.control.layout.fixes.finish.20261130")
return patches
'''
(r/'source/locale/ar-classical/open-logic-build-input-fixes-20261130.lua').write_text(lua)
print(json.dumps({'status':'PASS','exact_line_substitutions':len(rows),'source_files':len(set(x['path'] for x in rows))}))
