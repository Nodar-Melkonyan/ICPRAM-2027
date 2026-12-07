# The original RF algorithm had different parameters. As a result of empirical observations and launches, the following ones were chosen.

1 run_multiple_splits_rf(
2 features , labels ,
3 n_splits=20,
4 test_size=0.2,
5 n_estimators=350,
6 max_depth=None
7 )
