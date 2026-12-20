-- Expand explicitly marked setup code before CTM records, displays and exports
-- each example. Only reuse calculations, never a previous run or its output.
local parts = {}
function CodeBlock(block)
  if not (block.classes:includes("{pyodide-python}") or block.classes:includes("pyodide-python")) then return end
  local output, name, body = {}, nil, nil
  for line in (block.text .. "\n"):gmatch("([^\n]*)\n") do
    local start = line:match("^# begin: ([%w%-]+)$")
    local use = line:match("^# reuse: ([%w%-]+)$")
    if start then
      assert(not name and not parts[start], "Duplicate or nested setup: " .. start)
      name, body = start, {}
    elseif line == "# end" then
      assert(name and #body > 0, "Missing setup code")
      parts[name] = table.concat(body, "\n")
      name, body = nil, nil
    elseif use then
      assert(not name and parts[use], "Unknown or nested setup: " .. use)
      table.insert(output, parts[use])
    else
      if name then table.insert(body, line) end
      table.insert(output, line)
    end
  end
  assert(not name, "Unclosed setup in example")
  block.text = table.concat(output, "\n")
  return block
end

-- A figure file loads its script with src="../figures/...", which is right for the
-- course pages in pages/. Chapters rendered in place for quarto preview sit deeper
-- in modules/, so point the script at figures/ in the project root from there.
local function figure_scripts(el)
  if el.format == "html" and quarto.project.offset then
    el.text = el.text:gsub('src="%.%./figures/', 'src="' .. quarto.project.offset .. '/figures/')
    return el
  end
end
RawBlock = figure_scripts
RawInline = figure_scripts
