#!/usr/bin/env Rscript

# BGC class distribution across five Paenibacillus alvei strains
# Chord diagram generated with the circlize package.

# Install once if required:
# install.packages("circlize")

suppressPackageStartupMessages(library(circlize))

# -------------------------------------------------------------------------
# 1. BGC count matrix
# Rows: P. alvei strains
# Columns: biosynthetic gene cluster classes
# -------------------------------------------------------------------------

bgc_matrix <- matrix(
  c(
    28,  2, 3, 0, 3, 2,  # P. alvei JR949
    10,  3, 3, 2, 1, 2,  # P. alvei DSM 29
    15,  4, 3, 4, 3, 4,  # P. alvei A6-6i-x
    21,  3, 3, 4, 0, 3,  # P. alvei TS-15
    11,  4, 2, 1, 4, 3   # P. alvei B-LR1
  ),
  nrow = 5,
  byrow = TRUE,
  dimnames = list(
    c("JR949", "DSM 29", "A6-6i-x", "TS-15", "B-LR1"),
    c("NRPS", "RiPPs", "PKS-NRP hybrid", "PKS I", "PKS other", "Others")
  )
)

# -------------------------------------------------------------------------
# 2. Sector colour assignments
# Names must match the matrix row and column names exactly.
# -------------------------------------------------------------------------

sector_colours <- c(
  "JR949"          = "#E31A1C",
  "DSM 29"         = "#238B45",
  "A6-6i-x"        = "#2171B5",
  "TS-15"          = "#636363",
  "B-LR1"          = "#7A0177",
  "NRPS"           = "#F4A6C1",
  "RiPPs"          = "#222222",
  "PKS-NRP hybrid" = "#D9A441",
  "PKS I"          = "#B2182B",
  "PKS other"      = "#F28E2B",
  "Others"         = "#C77DBB"
)

# Confirm that every matrix sector has a corresponding colour.
required_sectors <- c(rownames(bgc_matrix), colnames(bgc_matrix))
if (!all(required_sectors %in% names(sector_colours))) {
  stop("A colour is missing for one or more matrix sectors.")
}

# -------------------------------------------------------------------------
# 3. Export the chord diagram
# -------------------------------------------------------------------------

output_file <- "bgc_class_distribution_chord_diagram.pdf"

pdf(
  file = output_file,
  width = 10,
  height = 10,
  useDingbats = FALSE
)

circlize::circos.clear()

circlize::chordDiagram(
  x = bgc_matrix,
  grid.col = sector_colours,
  transparency = 0.35,
  annotationTrack = "grid",
  preAllocateTracks = list(track.height = 0.12),
  directional = 0
)

# Add readable sector labels.
circlize::circos.trackPlotRegion(
  track.index = 1,
  panel.fun = function(x, y) {
    sector_name <- circlize::get.cell.meta.data("sector.index")
    xlim <- circlize::get.cell.meta.data("xlim")
    ylim <- circlize::get.cell.meta.data("ylim")

    circlize::circos.text(
      x = mean(xlim),
      y = ylim[1] + 0.1,
      labels = sector_name,
      facing = "clockwise",
      niceFacing = TRUE,
      adj = c(0, 0.5),
      cex = 0.75
    )
  },
  bg.border = NA
)

title(
  "Distribution of biosynthetic gene cluster classes\nacross P. alvei strains",
  cex.main = 1
)

dev.off()
circlize::circos.clear()

message("Chord diagram saved to: ", normalizePath(output_file))
