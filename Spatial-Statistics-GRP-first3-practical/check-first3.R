stopifnot(file.exists("index.Rmd"), file.exists("_bookdown.yml"))
packages <- c("bookdown", "rmarkdown", "knitr", "sf", "spData", "spdep")
missing <- packages[!vapply(packages, requireNamespace, logical(1), quietly=TRUE)]
if (length(missing)) stop("Missing packages: ", paste(missing, collapse=", "))
x <- sf::st_as_sf(spData::columbus)
stopifnot(all(c("CRIME", "INC", "HOVAL") %in% names(x)))
nb <- spdep::poly2nb(x, queen=TRUE)
stopifnot(length(nb)==nrow(x))
cat("Preflight OK. Now render the book.
")
