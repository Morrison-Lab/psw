-- Keep each panel of a multi-panel figure inside its table cell in Word output.
--
-- Quarto lays out side-by-side panels as a table, and makes each image as wide
-- as its column (3.25in for two columns). The table's cell margins leave less
-- room than that, so Word cuts off the right edge of the image.
-- This filter runs after Quarto builds the tables, and shrinks each image to
-- the room that is left.

-- A figure with subcaptions nests a second table in each cell. Each of the two
-- cells takes Word's default margins, 0.08in on the left and on the right.
local CELL_MARGINS = 2 * 0.16
-- The nested tables are together about 5% narrower than the columns (measured
-- in the output for two, three, and four columns).
local NESTED_TABLES = 0.95
-- Slack for rounding.
local SLACK = 0.04

local function shrink(img)
  -- Only the panel layout sets an image width in inches.
  local column = tonumber((img.attributes.width or ""):match("^([%d.]+)in$"))
  if not column then
    return nil
  end
  local room = NESTED_TABLES * column - CELL_MARGINS - SLACK
  if room <= 0 then
    return nil
  end
  img.attributes.width = string.format("%.2fin", room)
  img.attributes.height = nil
  return img
end

if not quarto.doc.is_format("docx") then
  return {}
end

return {
  {
    -- Stop at the outer table, so that no image shrinks twice.
    traverse = "topdown",
    Table = function(tbl)
      return tbl:walk({ Image = shrink }), false
    end,
  },
}
