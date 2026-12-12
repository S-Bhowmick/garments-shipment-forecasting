# Model cards

## Approval risk
Fit on pooled retail handoffs before October 2017. Calibrate on October–December approvals handed over before January. Test January–July 2018 apparel approvals with known handoff. Unresolved cases can bias results toward fast dispatch. Late means carrier timestamp strictly after the only supplied deadline. Features assume basket and deadline fixed at approval and prompt handoff reporting.

Standardized logistic regression yields additive log odds. Subsequent sigmoid calibration adjusts intercept and slope. The 15% review threshold assumes missed delays cost more than reviews. Independent-feature linear SHAP uses standardized inputs centered on the training mean times calibrated coefficients. Apply sigmoid to their sum plus base log odds. The prior delay fraction has the largest permutation Brier increase. Dependence limits interpretation. No causal claims.

## Handoff date
Shallow boosted trees minimize absolute loss for skewed duration. Compare to the training median. Add and subtract the 90th percentile absolute calibration residual and floor at zero. Coverage below 90% argues against contractual promises. Review standardized feature shifts above 0.5. Product mix shifts substantially between pooled and apparel cohorts.

## Calendar
19 monthly totals from January 2017 through July 2018. Rolling origins predict individual months at leads 1, 3 and 6. Compare last value, same month last year and exponential level with alpha 0.4. Also test three-month mean one step ahead. Too few full seasons for reliable decomposition. Error equals actual minus predicted. WAPE divides total absolute error by volume. MASE uses each origin's mean absolute first difference. One-step bands use prior absolute errors at the empirical 90th percentile. Only seven evaluation months. No independent confirmation after comparison.

## Open book
May 14 selected retrospectively for three recent open orders. Simulate 5,000 interpolated calibration residual draws conditional on surviving to snapshot. Assign a shared uniform percentile per seller per draw and independence across sellers. Assume eventual full dispatch. Shift days subject to snapshot floor. Conditional lateness here differs from approval risk. Equal interval endpoints arise when almost every draw puts all orders in May. Rare deferrals still affect the mean.

Add observed handoffs to value times probability of dispatch before June. Exposure uses probability of missing deadline even within May. Priority multiplies exposure by one plus urgency divided by one plus nonnegative remaining whole days. The partial helper weights units by fraction, price and probability. No partial records observed. Compare May's full-month last-value estimate of USD 158.40 with May 14's limited book USD 117.56. Different origins and future bookings prevent direct accuracy ranking.
