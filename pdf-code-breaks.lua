-- Let long inline code break across lines in PDF output.
--
-- LaTeX breaks inline code only at its spaces and hyphens, so a long function
-- name or URL near the end of a line ran past the margin, and the edge of the
-- page could cut it off (#963). This filter allows a break after the
-- punctuation inside such a word. LaTeX adds no hyphen there, because a hyphen
-- would look like part of the code.
--
-- Code blocks wrap through the fvextra package, in _quarto.yml.

-- A word this short fits on a line without a break of its own.
local MIN_WORD_LENGTH = 15

-- The cost of a break, from 0 (free) to 10000 (never): above the 50 that a
-- hyphenated word costs, so that LaTeX prefers to hyphenate the prose.
local BREAK = "\\penalty200{}"

local function has_long_word(text)
  for word in text:gmatch("%S+") do
    if utf8.len(word) >= MIN_WORD_LENGTH then
      return true
    end
  end
  return false
end

local function to_latex(code)
  local doc = pandoc.Pandoc({ pandoc.Plain({ code }) })
  return pandoc.write(doc, "latex")
end

-- Break only before a letter or digit. That keeps marks such as :: and ()
-- whole, and keeps a comma that follows the code off the next line.
local function add_breaks(latex)
  return (latex:gsub("([_#&/.,=(:])(%w)", "%1" .. BREAK .. "%2"))
end

local breakable = {
  traverse = "topdown",
  -- pandoc drops raw LaTeX from a heading's PDF bookmark
  Header = function(heading)
    return heading, false
  end,
  Code = function(code)
    -- code with a language is highlighted, and pandoc sets it another way
    if #code.classes > 0 or not has_long_word(code.text) then
      return nil
    end
    return pandoc.RawInline("latex", add_breaks(to_latex(code)))
  end,
}

if not FORMAT:match("latex") then
  return {}
end

-- Walk only the body: pandoc also drops raw LaTeX from the PDF's title.
return {
  {
    Pandoc = function(doc)
      doc.blocks = doc.blocks:walk(breakable)
      return doc
    end,
  },
}
