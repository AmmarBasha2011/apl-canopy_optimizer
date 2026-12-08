# مكتبة canopy_optimizer للغة APL

مكتبة canopy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `canopy`.

## التثبيت

```
عمار مكتبة تحميل canopy_optimizer
```

أو من داخل مشروعك:

```apl
استورد canopy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `canopy`، فلازم تكون متسطبة:

```
pip install canopy-optimizer
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 50، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كانوبي_باكتيست_ينجين_باكتيست_نتيجة` | `canopy.backtest.engine.BacktestResult` | دالة |
| `كانوبي_باكتيست_ينجين_باكتيست_نتيجة_سوماري` | `canopy.backtest.engine.BacktestResult.summary` | دالة |
| `كانوبي_باكتيست_ينجين_باكتيست_ينجين` | `canopy.backtest.engine.BacktestEngine` | دالة |
| `كانوبي_باكتيست_ينجين_باكتيست_ينجين_شغّل` | `canopy.backtest.engine.BacktestEngine.run` | دالة |
| `كانوبي_بيانات_لودير_بيانات_لودير` | `canopy.data.loader.DataLoader` | دالة |
| `كانوبي_بيانات_لودير_بيانات_لودير_باركويت` | `canopy.data.loader.DataLoader.parquet` | دالة |
| `كانوبي_بيانات_لودير_بيانات_لودير_داتافرام` | `canopy.data.loader.DataLoader.dataframe` | دالة |
| `كانوبي_بيانات_لودير_بيانات_لودير_كسف` | `canopy.data.loader.DataLoader.csv` | دالة |
| `كانوبي_بيانات_لودير_بيانات_لودير_يفينانك` | `canopy.data.loader.DataLoader.yfinance` | دالة |
| `كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير` | `canopy.viz.ChartEngine.CanopyVisualizer` | دالة |
| `كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير_بلوت_الوكاتيون` | `canopy.viz.ChartEngine.CanopyVisualizer.plot_allocation` | دالة |
| `كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير_بلوت_دراودون` | `canopy.viz.ChartEngine.CanopyVisualizer.plot_drawdown` | دالة |
| `كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير_بلوت_ديندروجرام` | `canopy.viz.ChartEngine.CanopyVisualizer.plot_dendrogram` | دالة |
| `كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير_بلوت_رولينج_شارب` | `canopy.viz.ChartEngine.CanopyVisualizer.plot_rolling_sharpe` | دالة |
| `كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير_بلوت_ريسك_كونتريبوتيون` | `canopy.viz.ChartEngine.CanopyVisualizer.plot_risk_contribution` | دالة |
| `كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير_بلوت_كوريلاتيون` | `canopy.viz.ChartEngine.CanopyVisualizer.plot_correlation` | دالة |
| `كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير_بلوت_كومولاتيف_ريتورنس` | `canopy.viz.ChartEngine.CanopyVisualizer.plot_cumulative_returns` | دالة |
| `كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير_بلوت_نيتورك` | `canopy.viz.ChartEngine.CanopyVisualizer.plot_network` | دالة |
| `كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير_بلوت_يجينفالوي_سبيكتروم` | `canopy.viz.ChartEngine.CanopyVisualizer.plot_eigenvalue_spectrum` | دالة |
| `كانوبي_كور_كلوستير_ينجين_جلب_كلوستير_فار` | `canopy.core.ClusterEngine.get_cluster_var` | دالة |
| `كانوبي_كور_كلوستير_ينجين_جلب_كواسي_دياج` | `canopy.core.ClusterEngine.get_quasi_diag` | دالة |
| `كانوبي_كور_كلوستير_ينجين_كوريل_ديست` | `canopy.core.ClusterEngine.correl_dist` | دالة |
| `كانوبي_كور_كلوستير_ينجين_كومبوت_لينكاج` | `canopy.core.ClusterEngine.compute_linkage` | دالة |
| `كانوبي_كور_كوفاريانك_ينجين_ديتون_كوفاريانك` | `canopy.core.CovarianceEngine.detone_covariance` | دالة |
| `كانوبي_كور_كوفاريانك_ينجين_دينويس_كوفاريانك` | `canopy.core.CovarianceEngine.denoise_covariance` | دالة |
| `كانوبي_كور_كوفاريانك_ينجين_ليدويت_ولف_شرينكاج` | `canopy.core.CovarianceEngine.ledoit_wolf_shrinkage` | دالة |
| `كانوبي_كور_كوفاريانك_ينجين_يوما_كوفاريانك` | `canopy.core.CovarianceEngine.ewma_covariance` | دالة |
| `كانوبي_ميتريكس_بيرفورمانك_انوالريتورن` | `canopy.metrics.performance.annualreturn` | دالة |
| `كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس` | `canopy.metrics.performance.PortfolioMetrics` | دالة |
| `كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس_انوالريتورن` | `canopy.metrics.performance.PortfolioMetrics.annualreturn` | دالة |
| `كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس_ريبورت` | `canopy.metrics.performance.PortfolioMetrics.report` | دالة |
| `كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس_سورتينو` | `canopy.metrics.performance.PortfolioMetrics.sortino` | دالة |
| `كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس_شارب` | `canopy.metrics.performance.PortfolioMetrics.sharpe` | دالة |
| `كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس_فولاتيليتي` | `canopy.metrics.performance.PortfolioMetrics.volatility` | دالة |
| `كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس_كالمار` | `canopy.metrics.performance.PortfolioMetrics.calmar` | دالة |
| `كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس_كفار` | `canopy.metrics.performance.PortfolioMetrics.cvar` | دالة |
| `كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس_ماكسدراودون` | `canopy.metrics.performance.PortfolioMetrics.maxdrawdown` | دالة |
| `كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس_ينفورماتيونراتيو` | `canopy.metrics.performance.PortfolioMetrics.informationratio` | دالة |
| `كانوبي_ميتريكس_بيرفورمانك_سورتينو` | `canopy.metrics.performance.sortino` | دالة |
| `كانوبي_ميتريكس_بيرفورمانك_شارب` | `canopy.metrics.performance.sharpe` | دالة |
| `كانوبي_ميتريكس_بيرفورمانك_فولاتيليتي` | `canopy.metrics.performance.volatility` | دالة |
| `كانوبي_ميتريكس_بيرفورمانك_كالمار` | `canopy.metrics.performance.calmar` | دالة |
| `كانوبي_ميتريكس_بيرفورمانك_كفار` | `canopy.metrics.performance.cvar` | دالة |
| `كانوبي_ميتريكس_بيرفورمانك_ماكسدراودون` | `canopy.metrics.performance.maxdrawdown` | دالة |
| `كانوبي_ميتريكس_بيرفورمانك_ينفورماتيونراتيو` | `canopy.metrics.performance.informationratio` | دالة |
| `كانوبي_وبتيميزيرس_HERC_جلب_وبتيمال_كلوستيرس` | `canopy.optimizers.HERC.get_optimal_clusters` | دالة |
| `كانوبي_وبتيميزيرس_HERC_هيرك_الوكاتيون` | `canopy.optimizers.HERC.herc_allocation` | دالة |
| `كانوبي_وبتيميزيرس_HRP_جلب_ريك_بيبارت` | `canopy.optimizers.HRP.get_rec_bipart` | دالة |
| `كانوبي_وبتيميزيرس_NCO_جلب_أدنى_فار_بورتفوليو` | `canopy.optimizers.NCO.get_min_var_portfolio` | دالة |
| `كانوبي_وبتيميزيرس_NCO_نكو_الوكاتيون` | `canopy.optimizers.NCO.nco_allocation` | دالة |
