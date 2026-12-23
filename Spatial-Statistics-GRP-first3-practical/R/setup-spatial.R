# 全书共用：Columbus, Ohio 示例数据（spData 自带）
stopifnot(requireNamespace("sf", quietly=TRUE), requireNamespace("spData", quietly=TRUE),
          requireNamespace("spdep", quietly=TRUE), requireNamespace("spatialreg", quietly=TRUE))
columbus <- sf::st_as_sf(spData::columbus)
stopifnot(all(c("CRIME", "INC", "HOVAL") %in% names(columbus)))
stopifnot(!anyNA(columbus[, c("CRIME", "INC", "HOVAL"), drop=TRUE]))
nb_queen <- spdep::poly2nb(columbus, queen=TRUE)
nb_rook <- spdep::poly2nb(columbus, queen=FALSE)
stopifnot(length(nb_queen)==nrow(columbus))
lw_queen <- spdep::nb2listw(nb_queen, style="W", zero.policy=TRUE)
