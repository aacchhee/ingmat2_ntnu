-- Some managed browsers block navigation to data: URLs. Keep the generated
-- JSXGraph frame sandboxed and embed its document directly on the page.
local function embed_board(block)
  local encoded = block.text:match('^<iframe src="data:text/html;base64,([^"]+)"')
  if not encoded then return end
  local title = {
    sets = "Mengder", bits = "Koder for platene", logic = "Sannhetstabell",
    proof = "Filer og programmer", periods = "Steglengde og periode", graphs = "Søk i en graf"
  }
  local name = block.text:match('id="discrete%-(%a+)"')
  if not title[name] then return end
  local document = quarto.base64.decode(encoded):gsub("&", "&amp;"):gsub('"', "&quot;")
    :gsub("<", "&lt;"):gsub(">", "&gt;")
  block.text = block.text:gsub('src="data:text/html;base64,[^"]+"', function()
    return 'title="' .. title[name] .. '" srcdoc="' .. document .. '"'
  end, 1)
  return block
end

-- Keep CTM mode keys so saved preferences follow readers across chapters.
-- Chapters with foundation-modes use the course labels.
function Pandoc(doc)
  if not doc.meta["foundation-modes"] then return end
  return doc:walk({
    RawBlock = function(block)
      if block.format ~= "html" then return end
      if block.text:find('id="discrete-', 1, true) then return embed_board(block) end
      if not block.text:find('class="ctm-modes"', 1, true) then return end
      block.text = block.text
        :gsub('(<button [^>]-data%-mode="lecture"[^>]*>)[^<]*', '%1Hovedløp')
        :gsub('data%-lecture="[^"]*"', 'data-lecture="Åpne ekstra forklaringer og forsøk når du trenger dem."')
        :gsub('data%-reading="[^"]*"', 'data-reading="Alle forklaringer og forsøk er åpne. Du kan lukke dem enkeltvis."')
      return block
    end
  })
end
