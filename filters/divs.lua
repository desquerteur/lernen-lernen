--[[
divs.lua – turns the book's fenced divs into Typst calls (PDF) or
labelled HTML blocks (web). Used by build.py for both outputs.

Supported divs (see README.md):
  ::: kurz | probieren | studie | achtung      callout boxes
  ::: vorlage            fill-in template page (own page, ruled tables)
      attribute zeilen=N pads every table inside to N body rows
  ::: {.linien n=8}      N ruled writing lines
  ::: seitenumbruch      page break (PDF) / print page break (web)
  ::: feedback           centred QR code and short link
  ::: technik            wrapper build.py puts around the lookup tables
]]

local CALLOUT_TITLES = {
  kurz = "Auf einen Blick",
  probieren = "Probier's aus",
  studie = "Was die Forschung sagt",
  achtung = "Achtung",
}

local is_typst = FORMAT:match("typst") ~= nil
local is_html = FORMAT:match("html") ~= nil

local function raw(s)
  if is_typst then return pandoc.RawBlock("typst", s) end
  return pandoc.RawBlock("html", s)
end

local function has(div, cls)
  for _, c in ipairs(div.classes) do
    if c == cls then return true end
  end
  return false
end

-- Evidence stars: "★★☆" → drawn stars in Typst (body fonts lack U+2605).
local function stars_inline(el)
  if not is_typst then return nil end
  local s = el.text
  if not s:find("★") and not s:find("☆") then return nil end
  local full, empty = 0, 0
  for _ in s:gmatch("★") do full = full + 1 end
  for _ in s:gmatch("☆") do empty = empty + 1 end
  local rest = s:gsub("★", ""):gsub("☆", "")
  local out = { pandoc.RawInline("typst", string.format("#stars(%d, %d)", full, full + empty)) }
  if #rest > 0 then table.insert(out, pandoc.Str(rest)) end
  return out
end

-- Pad the body of a table to n rows with empty cells.
local function pad_table(tbl, n)
  local body = tbl.bodies[1]
  if not body then return tbl end
  local ncols = #tbl.colspecs
  while #body.body < n do
    local cells = {}
    for _ = 1, ncols do table.insert(cells, pandoc.Cell({})) end
    table.insert(body.body, pandoc.Row(cells))
  end
  return tbl
end

local function linien(n)
  if is_typst then
    return raw(string.format("#linien(%d)", n))
  end
  local parts = { '<div class="linien" aria-hidden="true">' }
  for _ = 1, n do table.insert(parts, '<div class="linie"></div>') end
  table.insert(parts, "</div>")
  return raw(table.concat(parts))
end

-- Left-align columns that have no explicit alignment (Typst would centre them).
local function left_align(tbl)
  for i, cs in ipairs(tbl.colspecs) do
    if cs[1] == "AlignDefault" or cs[1] == pandoc.AlignDefault then
      tbl.colspecs[i] = { pandoc.AlignLeft, cs[2] }
    end
  end
  return tbl
end

-- Give columns without a width an equal share (fill-in tables must span the page).
local function equal_widths(tbl)
  local n = #tbl.colspecs
  local free, used = 0, 0
  for _, cs in ipairs(tbl.colspecs) do
    if cs[2] == nil or cs[2] == 0 then free = free + 1 else used = used + cs[2] end
  end
  if free == 0 then return tbl end
  local share = math.max(0.05, (1 - used) / free)
  for i, cs in ipairs(tbl.colspecs) do
    if cs[2] == nil or cs[2] == 0 then tbl.colspecs[i] = { cs[1], share } end
  end
  return tbl
end

function Div(div)
  for cls, title in pairs(CALLOUT_TITLES) do
    if has(div, cls) then
      if is_typst then
        local out = { raw(string.format('#callout("%s")[', cls)) }
        for _, b in ipairs(div.content) do table.insert(out, b) end
        table.insert(out, raw("]"))
        return out
      elseif is_html then
        div.classes = { "callout", "callout-" .. cls }
        table.insert(div.content, 1, raw('<p class="callout-title">' .. title .. "</p>"))
        div.attributes["role"] = "note"
        return div
      end
    end
  end

  if has(div, "seitenumbruch") then
    if is_typst then return raw("#pagebreak(weak: true)") end
    return raw('<div class="page-break" aria-hidden="true"></div>')
  end

  if has(div, "linien") then
    return linien(tonumber(div.attributes["n"] or "8") or 8)
  end

  if has(div, "vorlage") then
    local n = tonumber(div.attributes["zeilen"] or "")
    if n then
      div.content = div.content:walk({ Table = function(t) return pad_table(t, n) end })
    end
    div.content = div.content:walk({ Table = equal_widths })
    if is_typst then
      local out = { raw("#vorlage[") }
      for _, b in ipairs(div.content) do table.insert(out, b) end
      table.insert(out, raw("]"))
      return out
    end
    div.classes = { "vorlage" }
    return div
  end

  if has(div, "feedback") and is_typst then
    local out = { raw("#align(center)[") }
    for _, b in ipairs(div.content) do table.insert(out, b) end
    table.insert(out, raw("]"))
    return out
  end

  if has(div, "technik") then
    if is_typst then
      local out = { raw("#technik-table[") }
      for _, b in ipairs(div.content) do table.insert(out, b) end
      table.insert(out, raw("]"))
      return out
    end
    return div
  end
end

function Table(tbl)
  return left_align(tbl)
end

function Str(el)
  return stars_inline(el)
end
