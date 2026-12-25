-- Let long inline code break across lines in PDF output.
--
-- LaTeX breaks inline code only at its spaces, so a long function name or URL
-- near the end of a line ran past the margin, and the page could cut it off.
-- This filter allows a break after the punctuation inside such a word.
-- LaTeX takes one only where it finds no better place, and adds no hyphen,
-- because a hyphen would look like part of the code.
--
-- Highlighted and other code blocks wrap through fvextra, in _quarto.yml.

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

local function add_breaks(latex)
  -- pandoc writes _, # and & with a backslash
  latex = latex:gsub("\\[_#&]", function(mark)
    return mark .. BREAK
  end)
  -- skip a character after a backslash: it belongs to a command such as \/
  latex = latex:gsub("(\\?)([/.,=(:])", function(slash, mark)
    if slash == "\\" then
      return slash .. mark
    end
    return mark .. BREAK
  end)
  return latex
end

local breakable = {
  traverse = "topdown",
  -- a heading is also a bookmark, which cannot hold LaTeX commands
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

return { breakable }
