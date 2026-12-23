# 实操优先验收：失败就停止，不吞掉错误
required <- c("index.Rmd", "_bookdown.yml", "_output.yml", "references.bib",
              "R/setup-spatial.R", "R/case-study.R", "03-weights.Rmd", "14-case-study.Rmd")
stopifnot(all(file.exists(required)))
for (pkg in c("bookdown","rmarkdown","knitr","sf","spData","spdep","spatialreg")) {
  if (!requireNamespace(pkg, quietly=TRUE)) stop("Missing package: ",pkg)
}
source("R/setup-spatial.R", local=TRUE)
stopifnot(nrow(columbus)==49L, length(nb_queen)==49L,
          all(is.finite(columbus$CRIME)),
          length(spdep::lag.listw(lw_queen,columbus$CRIME,zero.policy=TRUE))==49L)
source("R/case-study.R", local=TRUE)
stopifnot(nrow(case_summary)==3L, all(is.finite(case_summary$AIC)))
bookdown::render_book("index.Rmd", "bookdown::gitbook", quiet=TRUE)
stopifnot(file.exists("docs/index.html"))
cat("PASS: data, weights, OLS/SAR/SEM, HTML build. See docs/index.html\n")
