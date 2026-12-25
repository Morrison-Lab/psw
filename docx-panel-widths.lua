-- Keep each panel of a multi-panel figure inside its table cell in Word output.
--
-- Quarto lays out a figure's side-by-side panels as a table, and makes each
-- image as wide as its column (3.25in for two columns). The cell margins leave
-- less room than that, so Word cuts off the right edge of the image.
-- This filter runs after Quarto builds the tables. It shrinks each image that
-- is wider than the room in its cell, and leaves the others alone.
-- It works from widths, so it skips:
-- - an image that has no width in inches (Quarto gives none to a captioned
--   image in a layout div when the image has no `#fig-` id);
-- - a table that states no column widths, as many Markdown tables do;
-- - a table with a cell that spans rows.

-- The text width to fit, in inches. The Word file does not state its page
-- margins, so the program that opens it picks them. This width allows for
-- 1.25in on each side of a letter page.
local TEXT_WIDTH = 6.0
-- Word's default left and right cell margins, in inches, added together.
local CELL_MARGINS = 0.16
-- Slack for table borders and rounding, in inches.
local SLACK = 0.05

local function inches(value)
  return tonumber((value or ""):match("^([%d.]+)in$"))
end

local function fit_image(img, room)
  local width = inches(img.attributes.width)
  if not width or width <= room then
    return nil
  end
  local height = inches(img.attributes.height)
  img.attributes.width = string.format("%.2fin", room)
  -- Keep the shape: scale a height in inches, and drop any other height, so
  -- that Word works it out from the width.
  img.attributes.height = height
    and string.format("%.2fin", height * room / width)
  return img
end

-- The rows of a table's head, bodies, and foot.
local function all_rows(tbl)
  -- Start from an empty list: extending `tbl.head.rows` would add the body rows
  -- to the table's head.
  local rows = pandoc.List({})
  rows:extend(tbl.head.rows)
  for _, body in ipairs(tbl.bodies) do
    rows:extend(body.head)
    rows:extend(body.body)
  end
  rows:extend(tbl.foot.rows)
  return rows
end

local function has_row_span(rows)
  for _, row in ipairs(rows) do
    for _, cell in ipairs(row.cells) do
      if cell.row_span > 1 then
        return true
      end
    end
  end
  return false
end

-- The width of the cell that starts at column `first`, as a share of the width
-- around the table, or nil if a column states no width.
local function cell_share(tbl, cell, first)
  local share = 0
  for i = first, first + cell.col_span - 1 do
    local column = tbl.colspecs[i] and tbl.colspecs[i][2]
    if not column then
      return nil
    end
    share = share + column
  end
  return share
end

-- Fit the images in a table that has `width` inches around it. A table inside
-- a cell gets that cell's room as its own width.
local function fit_table(tbl, width)
  local rows = all_rows(tbl)
  if has_row_span(rows) then
    return
  end
  for _, row in ipairs(rows) do
    local column = 1
    for _, cell in ipairs(row.cells) do
      local share = cell_share(tbl, cell, column)
      column = column + cell.col_span
      local room = share and share * width - CELL_MARGINS
      if room and room > SLACK then
        cell.contents = cell.contents:walk({
          traverse = "topdown",
          Table = function(inner)
            fit_table(inner, room)
            return inner, false
          end,
          Image = function(img)
            return fit_image(img, room - SLACK)
          end,
        })
      end
    end
  end
end

if not quarto.doc.is_format("docx") then
  return {}
end

return {
  {
    -- Stop at the outer table, because `fit_table` visits the ones inside it.
    traverse = "topdown",
    Table = function(tbl)
      fit_table(tbl, TEXT_WIDTH)
      return tbl, false
    end,
  },
}
