-- Keep each panel of a multi-panel figure inside its table cell in Word output.
--
-- Quarto lays out a figure's side-by-side panels as a table, and makes each
-- image as wide as its column (3.25in for two columns). The cell margins leave
-- less room than that, so Word cuts off the right edge of the image.
-- This filter runs after Quarto builds the tables. It shrinks each image that
-- is wider than the room in its cell, and leaves the others alone.
-- It cannot help an image that has no width in inches: Quarto gives none to a
-- captioned image in a layout div when the image has no `#fig-` id.

-- The text width to fit, in inches. The Word file does not state its page
-- margins, so the program that opens it picks them. This width allows for
-- 1.25in on each side of a letter page.
local TEXT_WIDTH = 6.0
-- Quarto makes a table inside a cell 98% as wide as the cell.
local NESTED_TABLE = 0.98
-- Word's default left and right cell margins, in inches, added together.
local CELL_MARGINS = 0.16
-- Slack for table borders and rounding, in inches.
local SLACK = 0.05

-- Call `visit(cell, column)` for each body cell of a table.
local function each_cell(tbl, visit)
  for _, body in ipairs(tbl.bodies) do
    for _, row in ipairs(body.body) do
      for i, cell in ipairs(row.cells) do
        visit(cell, i)
      end
    end
  end
end

-- How many tables, one inside another, these blocks hold.
local function table_depth(blocks)
  local deepest = 0
  blocks:walk({
    traverse = "topdown",
    Table = function(tbl)
      each_cell(tbl, function(cell)
        deepest = math.max(deepest, 1 + table_depth(cell.contents))
      end)
      return tbl, false
    end,
  })
  return deepest
end

-- Shrink the images in a layout table's cell that are wider than its room.
-- `fraction` is the column's share of the text width.
local function fit_images(cell, fraction)
  local nested = table_depth(cell.contents)
  local room = fraction * TEXT_WIDTH * NESTED_TABLE ^ nested
    - CELL_MARGINS * (1 + nested) - SLACK
  if room <= 0 then
    return
  end
  cell.contents = cell.contents:walk({
    Image = function(img)
      local width = (img.attributes.width or ""):match("^([%d.]+)in$")
      if width and tonumber(width) > room then
        img.attributes.width = string.format("%.2fin", room)
        img.attributes.height = nil
        return img
      end
    end,
  })
end

if not quarto.doc.is_format("docx") then
  return {}
end

return {
  {
    -- Stop at the outer table, whose cells hold any nested ones.
    traverse = "topdown",
    Table = function(tbl)
      -- A table with one column holds a single figure, not panels.
      if #tbl.colspecs > 1 then
        each_cell(tbl, function(cell, i)
          -- An ordinary Markdown table often states no column widths.
          local fraction = tbl.colspecs[i] and tbl.colspecs[i][2]
          if fraction then
            fit_images(cell, fraction)
          end
        end)
      end
      return tbl, false
    end,
  },
}
