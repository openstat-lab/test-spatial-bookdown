if (!requireNamespace("bookdown", quietly = TRUE)) install.packages("bookdown")
bookdown::render_book("index.Rmd", "bookdown::gitbook")
if (identical(Sys.getenv("BUILD_PDF"), "1")) {
  bookdown::render_book("index.Rmd", "bookdown::pdf_book")
}
