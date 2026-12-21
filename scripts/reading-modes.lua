-- Keep CTM's mode keys so saved preferences work across all four weeks.
-- Only the Gjøvik foundation chapters opt into these labels.
function Pandoc(doc)
  if not doc.meta["foundation-modes"] then return end
  return doc:walk({
    RawBlock = function(block)
      if block.format ~= "html" or not block.text:find('class="ctm-modes"', 1, true) then return end
      block.text = block.text
        :gsub('(<button [^>]-data%-mode="lecture"[^>]*>)[^<]*', '%1Hovedløp')
        :gsub('data%-lecture="[^"]*"', 'data-lecture="Åpne ekstra forklaringer og forsøk når du trenger dem."')
        :gsub('data%-reading="[^"]*"', 'data-reading="Alle forklaringer og forsøk er åpne. Du kan lukke dem enkeltvis."')
      return block
    end
  })
end
