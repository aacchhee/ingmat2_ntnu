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
