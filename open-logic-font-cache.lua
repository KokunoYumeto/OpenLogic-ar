-- MIT. Repair only a witnessed empty filename in a cached Scheherazade font.
-- luaotfload 3.29 can cache resources.filename relative to the first reader's
-- directory. A later chapter build finds the font through specification.resolved
-- but cannot reopen the stale relative resource path when embedding the PDF.
-- The source specification still identifies the same font. No glyph, metric,
-- shaping feature, character mapping, or nonempty filename is changed.
local function restore_resolved_filename(data, specification)
  if data.filename ~= "" or data.format ~= "truetype" then return end
  if data.psname ~= "Scheherazade-Regular" and
     data.psname ~= "Scheherazade-Bold" then return end
  local spec = type(specification) == "table" and specification
               or data.specification or {}
  local resolved = spec.resolved or spec.filename
  if type(resolved) ~= "string" or resolved == "" then return end
  local handle = io.open(resolved, "rb")
  if not handle then return end
  handle:close()
  data.filename = resolved
  if data.resources then data.resources.foundfilename = resolved end
  texio.write_nl("term and log", "OLP-FONT-CACHE-RESOLVED: " .. resolved)
end
luatexbase.add_to_callback("luaotfload.patch_font", restore_resolved_filename,
                          "olp.resolved_scheherazade_filename")
