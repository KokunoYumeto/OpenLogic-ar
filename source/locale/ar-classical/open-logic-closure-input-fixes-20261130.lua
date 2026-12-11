-- AI-produced: GPT-6 Astra Pro (OpenAI); ChatGPT Pro mode; effort not separately exposed.
-- Generated from the byte-bound CLOSURE_BUILD_INPUT_FIXES.json; unit files remain unchanged.
local patches = {
  {id=[=[OLP-0658-closure-layout-521]=], suffix=[=[/ar-classical-presentation/content/proof-theory/cut-elimination/interpolation.tex]=], line=521, before=[=[    \Lang L_{\OLMathNumeral{1}} &= \Lang L({\OLId{greek-variable}{Gamma}}, {\OLId{latin-looped}{R}}({\OLId{latin-ordinary}{c}}_{\OLMathNumeral{1}},\dots,{\OLId{latin-ordinary}{c}}_{\OLId{latin-ordinary}{n}})), &]=], after=[=[    \Lang L_{\OLMathNumeral{1}} &= \Lang L({\OLId{greek-variable}{Gamma}}, {\OLId{latin-looped}{R}}({\OLId{latin-ordinary}{c}}_{\OLMathNumeral{1}},\dots,{\OLId{latin-ordinary}{c}}_{\OLId{latin-ordinary}{n}})), \\]=], seen=0, opened=0},
  {id=[=[OLP-0684-closure-layout-47]=], suffix=[=[/ar-classical-presentation/content/proof-theory/proof-search/tableaux.tex]=], line=47, before=[=[\begin{maxwidth}]=], after=[=[\clearpage \begin{maxwidth}]=], seen=0, opened=0},
  {id=[=[OLP-0718-closure-tag-clearance-74]=], suffix=[=[/ar-classical-presentation/content/sets-functions-relations/inductive-defs-proofs/introduction.tex]=], line=74, before=[=[\tag{إضافة ${\OLId{latin-ordinary}{k}}+{\OLMathNumeral{1}}$ إلى الطرفين} \\]=], after=[=[\\ \intertext{(إضافة ${\OLId{latin-ordinary}{k}}+{\OLMathNumeral{1}}$ إلى الطرفين)}]=], seen=0, opened=0},
  {id=[=[OLP-0688-closure-unbraced-rule-index-103]=], suffix=[=[/ar-classical-presentation/content/proof-theory/propositions-as-types/proof-terms.tex]=], line=103, before=[=[    إما~${\OLMathNumeral{1}}$ وإما~${\OLMathNumeral{2}}$~(\Elim\land[i]).]=], after=[=[    إما~${\OLMathNumeral{1}}$ وإما~${\OLMathNumeral{2}}$~(\Elim\land[{\OLId{latin-ordinary}{i}}]).]=], seen=0, opened=0},
  {id=[=[OLP-0688-closure-unbraced-rule-index-105]=], suffix=[=[/ar-classical-presentation/content/proof-theory/propositions-as-types/proof-terms.tex]=], line=105, before=[=[    حيث~${\OLId{latin-ordinary}{i}}$ إما~${\OLMathNumeral{1}}$ وإما~${\OLMathNumeral{2}}$~(\Intro\lor[i]).]=], after=[=[    حيث~${\OLId{latin-ordinary}{i}}$ إما~${\OLMathNumeral{1}}$ وإما~${\OLMathNumeral{2}}$~(\Intro\lor[{\OLId{latin-ordinary}{i}}]).]=], seen=0, opened=0},
}
local function repair(line)
  local filename = tostring(status.filename or ""):gsub("\\", "/")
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
