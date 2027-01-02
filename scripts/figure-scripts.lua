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

-- A course build places the guide and all chapters together in pages/.
-- Only the source preview needs paths back into the module tree.
function Link(link)
  local input = quarto.doc.input_file:gsub("\\", "/")
  local part = link.target:match("^(%a+)%-%d%d%-.+%.qmd")
  if not part or not quarto.project.offset then return end
  if input:match("/g2024/") and part == "guide" then
    link.target = quarto.project.offset .. "/pages/" .. link.target
    return link
  end
  if not (input:match("/g2024/") or input:match("guide%-00%-python%.qmd$")) then return end
  -- Use IMAG2024 as the example for the two shared guide links in a source preview.
  local path = "modules/" .. part .. "/g2024/" .. link.target
  local file = io.open(quarto.project.directory .. "/" .. path:match("^[^#]+"), "r")
  if file then
    file:close()
    link.target = quarto.project.offset .. "/" .. path
    return link
  end
end
