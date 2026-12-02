"""مولّد تلقائياً — مكتبة filterpy لـ APL.

مرشحات كالمان والتتبع.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية filterpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FILTERPY_FUNCS = {
    "مرشحات_إحصاءات_إحصاءات_NEES": "filterpy.stats.stats.NEES",
    "مرشحات_إحصاءات_إحصاءات_أضف": "filterpy.stats.stats.add",
    "مرشحات_إحصاءات_إحصاءات_بلوت_3_د_كوفاريانك": "filterpy.stats.stats.plot_3d_covariance",
    "مرشحات_إحصاءات_إحصاءات_بلوت_جاوسيان": "filterpy.stats.stats.plot_gaussian",
    "مرشحات_إحصاءات_إحصاءات_بلوت_جاوسيان_بدف": "filterpy.stats.stats.plot_gaussian_pdf",
    "مرشحات_إحصاءات_إحصاءات_بلوت_جاوسيان_كدف": "filterpy.stats.stats.plot_gaussian_cdf",
    "مرشحات_إحصاءات_إحصاءات_بلوت_ديسكريت_كدف": "filterpy.stats.stats.plot_discrete_cdf",
    "مرشحات_إحصاءات_إحصاءات_بلوت_كوفاريانك": "filterpy.stats.stats.plot_covariance",
    "مرشحات_إحصاءات_إحصاءات_بلوت_كوفاريانك_يليبس": "filterpy.stats.stats.plot_covariance_ellipse",
    "مرشحات_إحصاءات_إحصاءات_جاوسيان": "filterpy.stats.stats.gaussian",
    "مرشحات_إحصاءات_إحصاءات_راند_ستودينت_ت": "filterpy.stats.stats.rand_student_t",
    "مرشحات_إحصاءات_إحصاءات_سجل_ليكيليهود": "filterpy.stats.stats.log_likelihood",
    "مرشحات_إحصاءات_إحصاءات_كوفاريانك_يليبس": "filterpy.stats.stats.covariance_ellipse",
    "مرشحات_إحصاءات_إحصاءات_لوجبدف": "filterpy.stats.stats.logpdf",
    "مرشحات_إحصاءات_إحصاءات_ليكيليهود": "filterpy.stats.stats.likelihood",
    "مرشحات_إحصاءات_إحصاءات_ماهالانوبيس": "filterpy.stats.stats.mahalanobis",
    "مرشحات_إحصاءات_إحصاءات_مول": "filterpy.stats.stats.mul",
    "مرشحات_إحصاءات_إحصاءات_مول_بدف": "filterpy.stats.stats.mul_pdf",
    "مرشحات_إحصاءات_إحصاءات_مولتيفاريات_جاوسيان": "filterpy.stats.stats.multivariate_gaussian",
    "مرشحات_إحصاءات_إحصاءات_مولتيفاريات_مولتيبلي": "filterpy.stats.stats.multivariate_multiply",
    "مرشحات_إحصاءات_إحصاءات_نورم_كدف": "filterpy.stats.stats.norm_cdf",
    "مرشحات_ديسكريت_بيس_ديسكريت_بيس_بريديكت": "filterpy.discrete_bayes.discrete_bayes.predict",
    "مرشحات_ديسكريت_بيس_ديسكريت_بيس_حدّث": "filterpy.discrete_bayes.discrete_bayes.update",
    "مرشحات_ديسكريت_بيس_ديسكريت_بيس_نورماليز": "filterpy.discrete_bayes.discrete_bayes.normalize",
    "مرشحات_غ_غ_صفّي_GHK_صفّي": "filterpy.gh.gh_filter.GHKFilter",
    "مرشحات_غ_غ_صفّي_GHK_صفّي_VRF": "filterpy.gh.gh_filter.GHKFilter.VRF",
    "مرشحات_غ_غ_صفّي_GHK_صفّي_VRF_بريديكتيون": "filterpy.gh.gh_filter.GHKFilter.VRF_prediction",
    "مرشحات_غ_غ_صفّي_GHK_صفّي_انحياز_خطأ": "filterpy.gh.gh_filter.GHKFilter.bias_error",
    "مرشحات_غ_غ_صفّي_GHK_صفّي_باتش_صفّي": "filterpy.gh.gh_filter.GHKFilter.batch_filter",
    "مرشحات_غ_غ_صفّي_GHK_صفّي_حدّث": "filterpy.gh.gh_filter.GHKFilter.update",
    "مرشحات_غ_غ_صفّي_GH_صفّي": "filterpy.gh.gh_filter.GHFilter",
    "مرشحات_غ_غ_صفّي_GH_صفّي_VRF": "filterpy.gh.gh_filter.GHFilter.VRF",
    "مرشحات_غ_غ_صفّي_GH_صفّي_VRF_بريديكتيون": "filterpy.gh.gh_filter.GHFilter.VRF_prediction",
    "مرشحات_غ_غ_صفّي_GH_صفّي_باتش_صفّي": "filterpy.gh.gh_filter.GHFilter.batch_filter",
    "مرشحات_غ_غ_صفّي_GH_صفّي_حدّث": "filterpy.gh.gh_filter.GHFilter.update",
    "مرشحات_غ_غ_صفّي_GH_صفّي_وردير": "filterpy.gh.gh_filter.GHFilterOrder",
    "مرشحات_غ_غ_صفّي_GH_صفّي_وردير_حدّث": "filterpy.gh.gh_filter.GHFilterOrder.update",
    "مرشحات_غ_غ_صفّي_بينيديكت_بورندير_كونستانتس": "filterpy.gh.gh_filter.benedict_bornder_constants",
    "مرشحات_غ_غ_صفّي_كريتيكال_دامبينج_باراميتيرس": "filterpy.gh.gh_filter.critical_damping_parameters",
    "مرشحات_غ_غ_صفّي_ليست_سكواريس_باراميتيرس": "filterpy.gh.gh_filter.least_squares_parameters",
    "مرشحات_غ_غ_صفّي_وبتيمال_نويس_سموثينج": "filterpy.gh.gh_filter.optimal_noise_smoothing",
    "مرشحات_كالمان_EKF_يكستينديد_كالمان_صفّي": "filterpy.kalman.EKF.ExtendedKalmanFilter",
    "مرشحات_كالمان_EKF_يكستينديد_كالمان_صفّي_بريديكت": "filterpy.kalman.EKF.ExtendedKalmanFilter.predict",
    "مرشحات_كالمان_EKF_يكستينديد_كالمان_صفّي_بريديكت_حدّث": "filterpy.kalman.EKF.ExtendedKalmanFilter.predict_update",
    "مرشحات_كالمان_EKF_يكستينديد_كالمان_صفّي_بريديكت_كس": "filterpy.kalman.EKF.ExtendedKalmanFilter.predict_x",
    "مرشحات_كالمان_EKF_يكستينديد_كالمان_صفّي_حدّث": "filterpy.kalman.EKF.ExtendedKalmanFilter.update",
    "مرشحات_كالمان_IMM_IMM_يستيماتور": "filterpy.kalman.IMM.IMMEstimator",
    "مرشحات_كالمان_IMM_IMM_يستيماتور_بريديكت": "filterpy.kalman.IMM.IMMEstimator.predict",
    "مرشحات_كالمان_IMM_IMM_يستيماتور_حدّث": "filterpy.kalman.IMM.IMMEstimator.update",
    "مرشحات_كالمان_UKF_ونسينتيد_كالمان_صفّي": "filterpy.kalman.UKF.UnscentedKalmanFilter",
    "مرشحات_كالمان_UKF_ونسينتيد_كالمان_صفّي_باتش_صفّي": "filterpy.kalman.UKF.UnscentedKalmanFilter.batch_filter",
    "مرشحات_كالمان_UKF_ونسينتيد_كالمان_صفّي_بريديكت": "filterpy.kalman.UKF.UnscentedKalmanFilter.predict",
    "مرشحات_كالمان_UKF_ونسينتيد_كالمان_صفّي_حدّث": "filterpy.kalman.UKF.UnscentedKalmanFilter.update",
    "مرشحات_كالمان_UKF_ونسينتيد_كالمان_صفّي_رتس_سموثير": "filterpy.kalman.UKF.UnscentedKalmanFilter.rts_smoother",
    "مرشحات_كالمان_UKF_ونسينتيد_كالمان_صفّي_كروس_فاريانك": "filterpy.kalman.UKF.UnscentedKalmanFilter.cross_variance",
    "مرشحات_كالمان_UKF_ونسينتيد_كالمان_صفّي_كومبوت_بروسيس_سيجماس": "filterpy.kalman.UKF.UnscentedKalmanFilter.compute_process_sigmas",
    "مرشحات_كالمان_ثابت_لاج_سموثير_ثابت_لاج_سموثير": "filterpy.kalman.fixed_lag_smoother.FixedLagSmoother",
    "مرشحات_كالمان_ثابت_لاج_سموثير_ثابت_لاج_سموثير_سموث": "filterpy.kalman.fixed_lag_smoother.FixedLagSmoother.smooth",
    "مرشحات_كالمان_ثابت_لاج_سموثير_ثابت_لاج_سموثير_سموث_باتش": "filterpy.kalman.fixed_lag_smoother.FixedLagSmoother.smooth_batch",
    "مرشحات_كالمان_سكوار_روت_سكوار_روت_كالمان_صفّي": "filterpy.kalman.square_root.SquareRootKalmanFilter",
    "مرشحات_كالمان_سكوار_روت_سكوار_روت_كالمان_صفّي_بريديكت": "filterpy.kalman.square_root.SquareRootKalmanFilter.predict",
    "مرشحات_كالمان_سكوار_روت_سكوار_روت_كالمان_صفّي_حدّث": "filterpy.kalman.square_root.SquareRootKalmanFilter.update",
    "مرشحات_كالمان_سكوار_روت_سكوار_روت_كالمان_صفّي_ريسيدوال_من": "filterpy.kalman.square_root.SquareRootKalmanFilter.residual_of",
    "مرشحات_كالمان_سكوار_روت_سكوار_روت_كالمان_صفّي_ميسوريمينت_من_حالة": "filterpy.kalman.square_root.SquareRootKalmanFilter.measurement_of_state",
    "مرشحات_كالمان_سيجما_بوينتس_جولير_سيجما_بوينتس": "filterpy.kalman.sigma_points.JulierSigmaPoints",
    "مرشحات_كالمان_سيجما_بوينتس_جولير_سيجما_بوينتس_سيجما_بوينتس": "filterpy.kalman.sigma_points.JulierSigmaPoints.sigma_points",
    "مرشحات_كالمان_سيجما_بوينتس_جولير_سيجما_بوينتس_نوم_سيجماس": "filterpy.kalman.sigma_points.JulierSigmaPoints.num_sigmas",
    "مرشحات_كالمان_سيجما_بوينتس_سيمبليكس_سيجما_بوينتس": "filterpy.kalman.sigma_points.SimplexSigmaPoints",
    "مرشحات_كالمان_سيجما_بوينتس_سيمبليكس_سيجما_بوينتس_سيجما_بوينتس": "filterpy.kalman.sigma_points.SimplexSigmaPoints.sigma_points",
    "مرشحات_كالمان_سيجما_بوينتس_سيمبليكس_سيجما_بوينتس_نوم_سيجماس": "filterpy.kalman.sigma_points.SimplexSigmaPoints.num_sigmas",
    "مرشحات_كالمان_سيجما_بوينتس_ميرو_سكاليد_سيجما_بوينتس": "filterpy.kalman.sigma_points.MerweScaledSigmaPoints",
    "مرشحات_كالمان_سيجما_بوينتس_ميرو_سكاليد_سيجما_بوينتس_سيجما_بوينتس": "filterpy.kalman.sigma_points.MerweScaledSigmaPoints.sigma_points",
    "مرشحات_كالمان_سيجما_بوينتس_ميرو_سكاليد_سيجما_بوينتس_نوم_سيجماس": "filterpy.kalman.sigma_points.MerweScaledSigmaPoints.num_sigmas",
    "مرشحات_كالمان_فادينج_ميموري_فادينج_كالمان_صفّي": "filterpy.kalman.fading_memory.FadingKalmanFilter",
    "مرشحات_كالمان_فادينج_ميموري_فادينج_كالمان_صفّي_باتش_صفّي": "filterpy.kalman.fading_memory.FadingKalmanFilter.batch_filter",
    "مرشحات_كالمان_فادينج_ميموري_فادينج_كالمان_صفّي_بريديكت": "filterpy.kalman.fading_memory.FadingKalmanFilter.predict",
    "مرشحات_كالمان_فادينج_ميموري_فادينج_كالمان_صفّي_جلب_بريديكتيون": "filterpy.kalman.fading_memory.FadingKalmanFilter.get_prediction",
    "مرشحات_كالمان_فادينج_ميموري_فادينج_كالمان_صفّي_حدّث": "filterpy.kalman.fading_memory.FadingKalmanFilter.update",
    "مرشحات_كالمان_فادينج_ميموري_فادينج_كالمان_صفّي_ريسيدوال_من": "filterpy.kalman.fading_memory.FadingKalmanFilter.residual_of",
    "مرشحات_كالمان_فادينج_ميموري_فادينج_كالمان_صفّي_ميسوريمينت_من_حالة": "filterpy.kalman.fading_memory.FadingKalmanFilter.measurement_of_state",
    "مرشحات_كالمان_كالمان_صفّي_باتش_صفّي": "filterpy.kalman.kalman_filter.batch_filter",
    "مرشحات_كالمان_كالمان_صفّي_بريديكت": "filterpy.kalman.kalman_filter.predict",
    "مرشحات_كالمان_كالمان_صفّي_بريديكت_ستيديستات": "filterpy.kalman.kalman_filter.predict_steadystate",
    "مرشحات_كالمان_كالمان_صفّي_حدّث": "filterpy.kalman.kalman_filter.update",
    "مرشحات_كالمان_كالمان_صفّي_حدّث_ستيديستات": "filterpy.kalman.kalman_filter.update_steadystate",
    "مرشحات_كالمان_كالمان_صفّي_رتس_سموثير": "filterpy.kalman.kalman_filter.rts_smoother",
    "مرشحات_كالمان_كالمان_صفّي_كالمان_صفّي": "filterpy.kalman.kalman_filter.KalmanFilter",
    "مرشحات_كالمان_كالمان_صفّي_كالمان_صفّي_باتش_صفّي": "filterpy.kalman.kalman_filter.KalmanFilter.batch_filter",
    "مرشحات_كالمان_كالمان_صفّي_كالمان_صفّي_بريديكت": "filterpy.kalman.kalman_filter.KalmanFilter.predict",
    "مرشحات_كالمان_كالمان_صفّي_كالمان_صفّي_بريديكت_ستيديستات": "filterpy.kalman.kalman_filter.KalmanFilter.predict_steadystate",
    "مرشحات_كالمان_كالمان_صفّي_كالمان_صفّي_تيست_ماتريكس_ديمينسيونس": "filterpy.kalman.kalman_filter.KalmanFilter.test_matrix_dimensions",
    "مرشحات_كالمان_كالمان_صفّي_كالمان_صفّي_جلب_بريديكتيون": "filterpy.kalman.kalman_filter.KalmanFilter.get_prediction",
    "مرشحات_كالمان_كالمان_صفّي_كالمان_صفّي_جلب_حدّث": "filterpy.kalman.kalman_filter.KalmanFilter.get_update",
    "مرشحات_كالمان_كالمان_صفّي_كالمان_صفّي_حدّث": "filterpy.kalman.kalman_filter.KalmanFilter.update",
    "مرشحات_كالمان_كالمان_صفّي_كالمان_صفّي_حدّث_ستيديستات": "filterpy.kalman.kalman_filter.KalmanFilter.update_steadystate",
    "مرشحات_كالمان_كالمان_صفّي_كالمان_صفّي_حدّث_سيكوينتيال": "filterpy.kalman.kalman_filter.KalmanFilter.update_sequential",
    "مرشحات_كالمان_كالمان_صفّي_كالمان_صفّي_حدّث_كوريلاتيد": "filterpy.kalman.kalman_filter.KalmanFilter.update_correlated",
    "مرشحات_كالمان_كالمان_صفّي_كالمان_صفّي_رتس_سموثير": "filterpy.kalman.kalman_filter.KalmanFilter.rts_smoother",
    "مرشحات_كالمان_كالمان_صفّي_كالمان_صفّي_ريسيدوال_من": "filterpy.kalman.kalman_filter.KalmanFilter.residual_of",
    "مرشحات_كالمان_كالمان_صفّي_كالمان_صفّي_سجل_ليكيليهود_من": "filterpy.kalman.kalman_filter.KalmanFilter.log_likelihood_of",
    "مرشحات_كالمان_كالمان_صفّي_كالمان_صفّي_ميسوريمينت_من_حالة": "filterpy.kalman.kalman_filter.KalmanFilter.measurement_of_state",
    "مرشحات_كالمان_ماي_MMAE_صفّي_بانك": "filterpy.kalman.mmae.MMAEFilterBank",
    "مرشحات_كالمان_ماي_MMAE_صفّي_بانك_بريديكت": "filterpy.kalman.mmae.MMAEFilterBank.predict",
    "مرشحات_كالمان_ماي_MMAE_صفّي_بانك_حدّث": "filterpy.kalman.mmae.MMAEFilterBank.update",
    "مرشحات_كالمان_ينسيمبل_كالمان_صفّي_ينسيمبل_كالمان_صفّي": "filterpy.kalman.ensemble_kalman_filter.EnsembleKalmanFilter",
    "مرشحات_كالمان_ينسيمبل_كالمان_صفّي_ينسيمبل_كالمان_صفّي_بريديكت": "filterpy.kalman.ensemble_kalman_filter.EnsembleKalmanFilter.predict",
    "مرشحات_كالمان_ينسيمبل_كالمان_صفّي_ينسيمبل_كالمان_صفّي_حدّث": "filterpy.kalman.ensemble_kalman_filter.EnsembleKalmanFilter.update",
    "مرشحات_كالمان_ينسيمبل_كالمان_صفّي_ينسيمبل_كالمان_صفّي_ينيتياليز": "filterpy.kalman.ensemble_kalman_filter.EnsembleKalmanFilter.initialize",
    "مرشحات_كالمان_ينفورماتيون_صفّي_ينفورماتيون_صفّي": "filterpy.kalman.information_filter.InformationFilter",
    "مرشحات_كالمان_ينفورماتيون_صفّي_ينفورماتيون_صفّي_باتش_صفّي": "filterpy.kalman.information_filter.InformationFilter.batch_filter",
    "مرشحات_كالمان_ينفورماتيون_صفّي_ينفورماتيون_صفّي_بريديكت": "filterpy.kalman.information_filter.InformationFilter.predict",
    "مرشحات_كالمان_ينفورماتيون_صفّي_ينفورماتيون_صفّي_حدّث": "filterpy.kalman.information_filter.InformationFilter.update",
    "مرشحات_كومون_ديسكريتيزاتيون_Q_ديسكريت_وهيت_نويس": "filterpy.common.discretization.Q_discrete_white_noise",
    "مرشحات_كومون_ديسكريتيزاتيون_Q_كونتينواوس_وهيت_نويس": "filterpy.common.discretization.Q_continuous_white_noise",
    "مرشحات_كومون_ديسكريتيزاتيون_فان_لون_ديسكريتيزاتيون": "filterpy.common.discretization.van_loan_discretization",
    "مرشحات_كومون_ديسكريتيزاتيون_لينير_ود_ديسكريتاتيون": "filterpy.common.discretization.linear_ode_discretation",
    "مرشحات_كومون_ديسكريتيزاتيون_وردير_حسب_ديريفاتيف": "filterpy.common.discretization.order_by_derivative",
    "مرشحات_كومون_كينيماتيك_كينيماتيك_حالة_ترانسيتيون": "filterpy.common.kinematic.kinematic_state_transition",
    "مرشحات_كومون_كينيماتيك_كينيماتيك_كف": "filterpy.common.kinematic.kinematic_kf",
    "مرشحات_كومون_هيلبيرس_انسخ_ستاتيس": "filterpy.common.helpers.copy_states",
    "مرشحات_كومون_هيلبيرس_اوتير_ضرب_مجموع": "filterpy.common.helpers.outer_product_sum",
    "مرشحات_كومون_هيلبيرس_بريتي_نص": "filterpy.common.helpers.pretty_str",
    "مرشحات_كومون_هيلبيرس_برينت": "filterpy.common.helpers.pprint",
    "مرشحات_كومون_هيلبيرس_رونج_كوتا_4": "filterpy.common.helpers.runge_kutta4",
    "مرشحات_كومون_هيلبيرس_ريبر_نص": "filterpy.common.helpers.repr_string",
    "مرشحات_كومون_هيلبيرس_ريشاب_ز": "filterpy.common.helpers.reshape_z",
    "مرشحات_كومون_هيلبيرس_سافير": "filterpy.common.helpers.Saver",
    "مرشحات_كومون_هيلبيرس_سافير_إلى_اري": "filterpy.common.helpers.Saver.to_array",
    "مرشحات_كومون_هيلبيرس_سافير_ساف": "filterpy.common.helpers.Saver.save",
    "مرشحات_كومون_هيلبيرس_سافير_سطّح": "filterpy.common.helpers.Saver.flatten",
    "مرشحات_كومون_هيلبيرس_كومبار_كف": "filterpy.common.helpers.compare_kf",
    "مرشحات_كومون_هيلبيرس_ينف_دياجونال": "filterpy.common.helpers.inv_diagonal",
    "مرشحات_ليستسق_ليست_سكواريس_ليست_سكواريس_صفّي": "filterpy.leastsq.least_squares.LeastSquaresFilter",
    "مرشحات_ليستسق_ليست_سكواريس_ليست_سكواريس_صفّي_حدّث": "filterpy.leastsq.least_squares.LeastSquaresFilter.update",
    "مرشحات_ليستسق_ليست_سكواريس_ليست_سكواريس_صفّي_ريسيت": "filterpy.leastsq.least_squares.LeastSquaresFilter.reset",
    "مرشحات_ليستسق_ليست_سكواريس_ليست_سكواريس_صفّي_يرورس": "filterpy.leastsq.least_squares.LeastSquaresFilter.errors",
    "مرشحات_مونت_كارلو_ريسامبلينج_ريسيدوال_ريسامبل": "filterpy.monte_carlo.resampling.residual_resample",
    "مرشحات_مونت_كارلو_ريسامبلينج_ستراتيفيد_ريسامبل": "filterpy.monte_carlo.resampling.stratified_resample",
    "مرشحات_مونت_كارلو_ريسامبلينج_سيستيماتيك_ريسامبل": "filterpy.monte_carlo.resampling.systematic_resample",
    "مرشحات_مونت_كارلو_ريسامبلينج_مولتينوميال_ريسامبل": "filterpy.monte_carlo.resampling.multinomial_resample",
    "مرشحات_ميموري_فادينج_ميموري_فادينج_ميموري_صفّي": "filterpy.memory.fading_memory.FadingMemoryFilter",
    "مرشحات_ميموري_فادينج_ميموري_فادينج_ميموري_صفّي_حدّث": "filterpy.memory.fading_memory.FadingMemoryFilter.update",
    "مرشحات_هينفينيتي_هينفينيتي_صفّي_H_ينفينيتي_صفّي": "filterpy.hinfinity.hinfinity_filter.HInfinityFilter",
    "مرشحات_هينفينيتي_هينفينيتي_صفّي_H_ينفينيتي_صفّي_باتش_صفّي": "filterpy.hinfinity.hinfinity_filter.HInfinityFilter.batch_filter",
    "مرشحات_هينفينيتي_هينفينيتي_صفّي_H_ينفينيتي_صفّي_بريديكت": "filterpy.hinfinity.hinfinity_filter.HInfinityFilter.predict",
    "مرشحات_هينفينيتي_هينفينيتي_صفّي_H_ينفينيتي_صفّي_جلب_بريديكتيون": "filterpy.hinfinity.hinfinity_filter.HInfinityFilter.get_prediction",
    "مرشحات_هينفينيتي_هينفينيتي_صفّي_H_ينفينيتي_صفّي_حدّث": "filterpy.hinfinity.hinfinity_filter.HInfinityFilter.update",
    "مرشحات_هينفينيتي_هينفينيتي_صفّي_H_ينفينيتي_صفّي_ريسيدوال_من": "filterpy.hinfinity.hinfinity_filter.HInfinityFilter.residual_of",
    "مرشحات_هينفينيتي_هينفينيتي_صفّي_H_ينفينيتي_صفّي_ميسوريمينت_من_حالة": "filterpy.hinfinity.hinfinity_filter.HInfinityFilter.measurement_of_state",
    "مرشحات_يكسامبليس_جلب_رادار_جلب_رادار": "filterpy.examples.GetRadar.get_radar",
    "مرشحات_يكسامبليس_رادار_سيم_رادار_سيم": "filterpy.examples.radar_sim.RadarSim",
    "مرشحات_يكسامبليس_رادار_سيم_رادار_سيم_جلب_مدى": "filterpy.examples.radar_sim.RadarSim.get_range",
}

FILTERPY_CONSTS = {
}

IMPORT_MODULES = ['filterpy', 'filterpy.common.discretization', 'filterpy.common.helpers', 'filterpy.common.kinematic', 'filterpy.discrete_bayes.discrete_bayes', 'filterpy.examples.GetRadar', 'filterpy.examples.radar_sim', 'filterpy.gh.gh_filter', 'filterpy.hinfinity.hinfinity_filter', 'filterpy.kalman.CubatureKalmanFilter', 'filterpy.kalman.EKF', 'filterpy.kalman.IMM', 'filterpy.kalman.UKF', 'filterpy.kalman.ensemble_kalman_filter', 'filterpy.kalman.fading_memory', 'filterpy.kalman.fixed_lag_smoother', 'filterpy.kalman.information_filter', 'filterpy.kalman.kalman_filter', 'filterpy.kalman.mmae', 'filterpy.kalman.sigma_points', 'filterpy.kalman.square_root', 'filterpy.kalman.unscented_transform', 'filterpy.leastsq.least_squares', 'filterpy.memory.fading_memory', 'filterpy.monte_carlo.resampling', 'filterpy.stats.stats']
IMPORT_CHECK = r"(?<![\w.])(?:filterpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FILTERPY_HELP = [
    "# filterpy - مرشحات كالمان والتتبع",
]

_FILTERPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _filterpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FILTERPY_CONSTS:
        return FILTERPY_CONSTS[word]
    if word in FILTERPY_FUNCS:
        return FILTERPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FILTERPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FILTERPY_TOKEN.sub(_filterpy_replace, text)
