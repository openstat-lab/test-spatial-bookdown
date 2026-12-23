source("R/setup-spatial.R", local=TRUE)
d <- sf::st_drop_geometry(columbus)
ols <- lm(CRIME ~ INC + HOVAL, data=d)
sar <- spatialreg::lagsarlm(CRIME ~ INC + HOVAL, data=d, listw=lw_queen, zero.policy=TRUE)
sem <- spatialreg::errorsarlm(CRIME ~ INC + HOVAL, data=d, listw=lw_queen, zero.policy=TRUE)
case_summary <- data.frame(model=c("OLS","SAR","SEM"),
                           AIC=c(AIC(ols),AIC(sar),AIC(sem)),
                           n=c(nobs(ols),nobs(sar),nobs(sem)))
