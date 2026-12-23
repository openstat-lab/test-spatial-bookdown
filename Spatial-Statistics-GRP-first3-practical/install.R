packages <- c("bookdown","rmarkdown","knitr","sf","spData","spdep","spatialreg")
missing <- packages[!vapply(packages, requireNamespace, logical(1), quietly=TRUE)]
if (length(missing)) install.packages(missing, repos="https://cloud.r-project.org")
cat("Dependencies ready. Run source('check.R') next.\n")
