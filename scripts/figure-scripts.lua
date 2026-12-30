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

-- IMAG2024 links are relative to pages/ in a course build. In a standalone
-- chapter preview, resolve the same targets in the source tree.
function Link(link)
  if not quarto.doc.input_file:gsub("\\", "/"):match("/g2024/") then return end
  local part = link.target:match("^(%a+)%-%d%d%-.+%.qmd")
  if part == "guide" then
    link.target = "../../../pages/" .. link.target
  elseif part == "felles" or part == "pde" or part == "discrete" then
    link.target = "../../" .. part .. "/g2024/" .. link.target
  end
  return link
end
