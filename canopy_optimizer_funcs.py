"""مولّد تلقائياً — مكتبة canopy_optimizer لـ APL.

مكتبة canopy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية canopy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CANOPY_OPTIMIZER_FUNCS = {
    "كانوبي_باكتيست_ينجين_باكتيست_نتيجة": "canopy.backtest.engine.BacktestResult",
    "كانوبي_باكتيست_ينجين_باكتيست_نتيجة_سوماري": "canopy.backtest.engine.BacktestResult.summary",
    "كانوبي_باكتيست_ينجين_باكتيست_ينجين": "canopy.backtest.engine.BacktestEngine",
    "كانوبي_باكتيست_ينجين_باكتيست_ينجين_شغّل": "canopy.backtest.engine.BacktestEngine.run",
    "كانوبي_بيانات_لودير_بيانات_لودير": "canopy.data.loader.DataLoader",
    "كانوبي_بيانات_لودير_بيانات_لودير_باركويت": "canopy.data.loader.DataLoader.parquet",
    "كانوبي_بيانات_لودير_بيانات_لودير_داتافرام": "canopy.data.loader.DataLoader.dataframe",
    "كانوبي_بيانات_لودير_بيانات_لودير_كسف": "canopy.data.loader.DataLoader.csv",
    "كانوبي_بيانات_لودير_بيانات_لودير_يفينانك": "canopy.data.loader.DataLoader.yfinance",
    "كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير": "canopy.viz.ChartEngine.CanopyVisualizer",
    "كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير_بلوت_الوكاتيون": "canopy.viz.ChartEngine.CanopyVisualizer.plot_allocation",
    "كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير_بلوت_دراودون": "canopy.viz.ChartEngine.CanopyVisualizer.plot_drawdown",
    "كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير_بلوت_ديندروجرام": "canopy.viz.ChartEngine.CanopyVisualizer.plot_dendrogram",
    "كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير_بلوت_رولينج_شارب": "canopy.viz.ChartEngine.CanopyVisualizer.plot_rolling_sharpe",
    "كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير_بلوت_ريسك_كونتريبوتيون": "canopy.viz.ChartEngine.CanopyVisualizer.plot_risk_contribution",
    "كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير_بلوت_كوريلاتيون": "canopy.viz.ChartEngine.CanopyVisualizer.plot_correlation",
    "كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير_بلوت_كومولاتيف_ريتورنس": "canopy.viz.ChartEngine.CanopyVisualizer.plot_cumulative_returns",
    "كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير_بلوت_نيتورك": "canopy.viz.ChartEngine.CanopyVisualizer.plot_network",
    "كانوبي_فيز_تشارت_ينجين_كانوبي_فيسواليزير_بلوت_يجينفالوي_سبيكتروم": "canopy.viz.ChartEngine.CanopyVisualizer.plot_eigenvalue_spectrum",
    "كانوبي_كور_كلوستير_ينجين_جلب_كلوستير_فار": "canopy.core.ClusterEngine.get_cluster_var",
    "كانوبي_كور_كلوستير_ينجين_جلب_كواسي_دياج": "canopy.core.ClusterEngine.get_quasi_diag",
    "كانوبي_كور_كلوستير_ينجين_كوريل_ديست": "canopy.core.ClusterEngine.correl_dist",
    "كانوبي_كور_كلوستير_ينجين_كومبوت_لينكاج": "canopy.core.ClusterEngine.compute_linkage",
    "كانوبي_كور_كوفاريانك_ينجين_ديتون_كوفاريانك": "canopy.core.CovarianceEngine.detone_covariance",
    "كانوبي_كور_كوفاريانك_ينجين_دينويس_كوفاريانك": "canopy.core.CovarianceEngine.denoise_covariance",
    "كانوبي_كور_كوفاريانك_ينجين_ليدويت_ولف_شرينكاج": "canopy.core.CovarianceEngine.ledoit_wolf_shrinkage",
    "كانوبي_كور_كوفاريانك_ينجين_يوما_كوفاريانك": "canopy.core.CovarianceEngine.ewma_covariance",
    "كانوبي_ميتريكس_بيرفورمانك_انوالريتورن": "canopy.metrics.performance.annualreturn",
    "كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس": "canopy.metrics.performance.PortfolioMetrics",
    "كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس_انوالريتورن": "canopy.metrics.performance.PortfolioMetrics.annualreturn",
    "كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس_ريبورت": "canopy.metrics.performance.PortfolioMetrics.report",
    "كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس_سورتينو": "canopy.metrics.performance.PortfolioMetrics.sortino",
    "كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس_شارب": "canopy.metrics.performance.PortfolioMetrics.sharpe",
    "كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس_فولاتيليتي": "canopy.metrics.performance.PortfolioMetrics.volatility",
    "كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس_كالمار": "canopy.metrics.performance.PortfolioMetrics.calmar",
    "كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس_كفار": "canopy.metrics.performance.PortfolioMetrics.cvar",
    "كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس_ماكسدراودون": "canopy.metrics.performance.PortfolioMetrics.maxdrawdown",
    "كانوبي_ميتريكس_بيرفورمانك_بورتفوليو_ميتريكس_ينفورماتيونراتيو": "canopy.metrics.performance.PortfolioMetrics.informationratio",
    "كانوبي_ميتريكس_بيرفورمانك_سورتينو": "canopy.metrics.performance.sortino",
    "كانوبي_ميتريكس_بيرفورمانك_شارب": "canopy.metrics.performance.sharpe",
    "كانوبي_ميتريكس_بيرفورمانك_فولاتيليتي": "canopy.metrics.performance.volatility",
    "كانوبي_ميتريكس_بيرفورمانك_كالمار": "canopy.metrics.performance.calmar",
    "كانوبي_ميتريكس_بيرفورمانك_كفار": "canopy.metrics.performance.cvar",
    "كانوبي_ميتريكس_بيرفورمانك_ماكسدراودون": "canopy.metrics.performance.maxdrawdown",
    "كانوبي_ميتريكس_بيرفورمانك_ينفورماتيونراتيو": "canopy.metrics.performance.informationratio",
    "كانوبي_وبتيميزيرس_HERC_جلب_وبتيمال_كلوستيرس": "canopy.optimizers.HERC.get_optimal_clusters",
    "كانوبي_وبتيميزيرس_HERC_هيرك_الوكاتيون": "canopy.optimizers.HERC.herc_allocation",
    "كانوبي_وبتيميزيرس_HRP_جلب_ريك_بيبارت": "canopy.optimizers.HRP.get_rec_bipart",
    "كانوبي_وبتيميزيرس_NCO_جلب_أدنى_فار_بورتفوليو": "canopy.optimizers.NCO.get_min_var_portfolio",
    "كانوبي_وبتيميزيرس_NCO_نكو_الوكاتيون": "canopy.optimizers.NCO.nco_allocation",
}

CANOPY_OPTIMIZER_CONSTS = {
}

IMPORT_MODULES = ['canopy', 'canopy.MasterCanopy', 'canopy.backtest.engine', 'canopy.core.ClusterEngine', 'canopy.core.CovarianceEngine', 'canopy.data.loader', 'canopy.metrics.performance', 'canopy.optimizers.HERC', 'canopy.optimizers.HRP', 'canopy.optimizers.NCO', 'canopy.viz.ChartEngine']
IMPORT_CHECK = r"(?<![\w.])(?:canopy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CANOPY_OPTIMIZER_HELP = [
    "# canopy_optimizer - مكتبة canopy للغة APL",
]

_CANOPY_OPTIMIZER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _canopy_optimizer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CANOPY_OPTIMIZER_CONSTS:
        return CANOPY_OPTIMIZER_CONSTS[word]
    if word in CANOPY_OPTIMIZER_FUNCS:
        return CANOPY_OPTIMIZER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CANOPY_OPTIMIZER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CANOPY_OPTIMIZER_TOKEN.sub(_canopy_optimizer_replace, text)
