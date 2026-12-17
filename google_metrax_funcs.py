"""مولّد تلقائياً — مكتبة google_metrax لـ APL.

مكتبة google_metrax للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية metrax، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GOOGLE_METRAX_FUNCS = {
    "ميتراكس_أساس_ديفيد_نو_نان": "metrax.base.divide_no_nan",
    "ميتراكس_أساس_متوسط": "metrax.base.Average",
    "ميتراكس_أساس_متوسط_ريبلاك": "metrax.base.Average.replace",
    "ميتراكس_أساس_متوسط_فروم_موديل_اوتبوت": "metrax.base.Average.from_model_output",
    "ميتراكس_أساس_متوسط_كومبوت": "metrax.base.Average.compute",
    "ميتراكس_اوديو_ميتريكس_SNR": "metrax.audio_metrics.SNR",
    "ميتراكس_اوديو_ميتريكس_SNR_ريبلاك": "metrax.audio_metrics.SNR.replace",
    "ميتراكس_اوديو_ميتريكس_SNR_فروم_موديل_اوتبوت": "metrax.audio_metrics.SNR.from_model_output",
    "ميتراكس_تسجيل_بروتوكول_تسجيل_باكيند": "metrax.logging.protocol.LoggingBackend",
    "ميتراكس_تسجيل_بروتوكول_تسجيل_باكيند_أغلق": "metrax.logging.protocol.LoggingBackend.close",
    "ميتراكس_تسجيل_بروتوكول_تسجيل_باكيند_سجل_سكالار": "metrax.logging.protocol.LoggingBackend.log_scalar",
    "ميتراكس_تسجيل_تينسوربورد_باكيند_تينسوربورد_باكيند": "metrax.logging.tensorboard_backend.TensorboardBackend",
    "ميتراكس_تسجيل_تينسوربورد_باكيند_تينسوربورد_باكيند_أغلق": "metrax.logging.tensorboard_backend.TensorboardBackend.close",
    "ميتراكس_تسجيل_تينسوربورد_باكيند_تينسوربورد_باكيند_سجل_سكالار": "metrax.logging.tensorboard_backend.TensorboardBackend.log_scalar",
    "ميتراكس_تسجيل_واندب_باكيند_واندب_باكيند": "metrax.logging.wandb_backend.WandbBackend",
    "ميتراكس_تسجيل_واندب_باكيند_واندب_باكيند_أغلق": "metrax.logging.wandb_backend.WandbBackend.close",
    "ميتراكس_تسجيل_واندب_باكيند_واندب_باكيند_سجل_سكالار": "metrax.logging.wandb_backend.WandbBackend.log_scalar",
    "ميتراكس_رانكينج_ميتريكس_DCG_عند_K": "metrax.ranking_metrics.DCGAtK",
    "ميتراكس_رانكينج_ميتريكس_DCG_عند_K_ريبلاك": "metrax.ranking_metrics.DCGAtK.replace",
    "ميتراكس_رانكينج_ميتريكس_DCG_عند_K_فروم_موديل_اوتبوت": "metrax.ranking_metrics.DCGAtK.from_model_output",
    "ميتراكس_رانكينج_ميتريكس_MRR": "metrax.ranking_metrics.MRR",
    "ميتراكس_رانكينج_ميتريكس_MRR_ريبلاك": "metrax.ranking_metrics.MRR.replace",
    "ميتراكس_رانكينج_ميتريكس_MRR_فروم_موديل_اوتبوت": "metrax.ranking_metrics.MRR.from_model_output",
    "ميتراكس_رانكينج_ميتريكس_NDCG_عند_K": "metrax.ranking_metrics.NDCGAtK",
    "ميتراكس_رانكينج_ميتريكس_NDCG_عند_K_ريبلاك": "metrax.ranking_metrics.NDCGAtK.replace",
    "ميتراكس_رانكينج_ميتريكس_بريسيسيون_عند_K": "metrax.ranking_metrics.PrecisionAtK",
    "ميتراكس_رانكينج_ميتريكس_بريسيسيون_عند_K_ريبلاك": "metrax.ranking_metrics.PrecisionAtK.replace",
    "ميتراكس_رانكينج_ميتريكس_توب_K_رانكينج_متري": "metrax.ranking_metrics.TopKRankingMetric",
    "ميتراكس_رانكينج_ميتريكس_توب_K_رانكينج_متري_ريبلاك": "metrax.ranking_metrics.TopKRankingMetric.replace",
    "ميتراكس_رانكينج_ميتريكس_توب_K_رانكينج_متري_فروم_موديل_اوتبوت": "metrax.ranking_metrics.TopKRankingMetric.from_model_output",
    "ميتراكس_رانكينج_ميتريكس_ريكال_عند_K": "metrax.ranking_metrics.RecallAtK",
    "ميتراكس_رانكينج_ميتريكس_ريكال_عند_K_ريبلاك": "metrax.ranking_metrics.RecallAtK.replace",
    "ميتراكس_رانكينج_ميتريكس_متوسط_بريسيسيون_عند_K": "metrax.ranking_metrics.AveragePrecisionAtK",
    "ميتراكس_رانكينج_ميتريكس_متوسط_بريسيسيون_عند_K_ريبلاك": "metrax.ranking_metrics.AveragePrecisionAtK.replace",
    "ميتراكس_رانكينج_ميتريكس_متوسط_بريسيسيون_عند_K_فروم_موديل_اوتبوت": "metrax.ranking_metrics.AveragePrecisionAtK.from_model_output",
    "ميتراكس_رانكينج_ميتريكس_متوسط_بريسيسيون_عند_K_متوسط_بريسيسيون_عند_كس": "metrax.ranking_metrics.AveragePrecisionAtK.average_precision_at_ks",
    "ميتراكس_ريجريسيون_ميتريكس_MAE": "metrax.regression_metrics.MAE",
    "ميتراكس_ريجريسيون_ميتريكس_MAE_ريبلاك": "metrax.regression_metrics.MAE.replace",
    "ميتراكس_ريجريسيون_ميتريكس_MAE_فروم_موديل_اوتبوت": "metrax.regression_metrics.MAE.from_model_output",
    "ميتراكس_ريجريسيون_ميتريكس_MSE": "metrax.regression_metrics.MSE",
    "ميتراكس_ريجريسيون_ميتريكس_MSE_ريبلاك": "metrax.regression_metrics.MSE.replace",
    "ميتراكس_ريجريسيون_ميتريكس_MSE_فروم_موديل_اوتبوت": "metrax.regression_metrics.MSE.from_model_output",
    "ميتراكس_ريجريسيون_ميتريكس_RMSE": "metrax.regression_metrics.RMSE",
    "ميتراكس_ريجريسيون_ميتريكس_RMSE_ريبلاك": "metrax.regression_metrics.RMSE.replace",
    "ميتراكس_ريجريسيون_ميتريكس_RMSE_كومبوت": "metrax.regression_metrics.RMSE.compute",
    "ميتراكس_ريجريسيون_ميتريكس_رسكواريد": "metrax.regression_metrics.RSQUARED",
    "ميتراكس_ريجريسيون_ميتريكس_رسكواريد_ريبلاك": "metrax.regression_metrics.RSQUARED.replace",
    "ميتراكس_ريجريسيون_ميتريكس_رسكواريد_فروم_موديل_اوتبوت": "metrax.regression_metrics.RSQUARED.from_model_output",
    "ميتراكس_ريجريسيون_ميتريكس_رسكواريد_كومبوت": "metrax.regression_metrics.RSQUARED.compute",
    "ميتراكس_ريجريسيون_ميتريكس_رسكواريد_ميرج": "metrax.regression_metrics.RSQUARED.merge",
    "ميتراكس_ريجريسيون_ميتريكس_رسكواريد_يمبتي": "metrax.regression_metrics.RSQUARED.empty",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_AUCPR": "metrax.classification_metrics.AUCPR",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_AUCPR_ريبلاك": "metrax.classification_metrics.AUCPR.replace",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_AUCPR_فروم_موديل_اوتبوت": "metrax.classification_metrics.AUCPR.from_model_output",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_AUCPR_كومبوت": "metrax.classification_metrics.AUCPR.compute",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_AUCPR_ميرج": "metrax.classification_metrics.AUCPR.merge",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_AUCPR_يمبتي": "metrax.classification_metrics.AUCPR.empty",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_AUCPR_ينتيربولات_بر_اوك": "metrax.classification_metrics.AUCPR.interpolate_pr_auc",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_F_بيتا_سكور": "metrax.classification_metrics.FBetaScore",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_F_بيتا_سكور_ريبلاك": "metrax.classification_metrics.FBetaScore.replace",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_F_بيتا_سكور_فروم_موديل_اوتبوت": "metrax.classification_metrics.FBetaScore.from_model_output",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_F_بيتا_سكور_كومبوت": "metrax.classification_metrics.FBetaScore.compute",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_F_بيتا_سكور_يمبتي": "metrax.classification_metrics.FBetaScore.empty",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_اكوراسي": "metrax.classification_metrics.Accuracy",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_اكوراسي_ريبلاك": "metrax.classification_metrics.Accuracy.replace",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_اكوراسي_فروم_موديل_اوتبوت": "metrax.classification_metrics.Accuracy.from_model_output",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_اوكروك": "metrax.classification_metrics.AUCROC",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_اوكروك_ريبلاك": "metrax.classification_metrics.AUCROC.replace",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_اوكروك_فروم_موديل_اوتبوت": "metrax.classification_metrics.AUCROC.from_model_output",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_اوكروك_كومبوت": "metrax.classification_metrics.AUCROC.compute",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_اوكروك_ميرج": "metrax.classification_metrics.AUCROC.merge",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_اوكروك_يمبتي": "metrax.classification_metrics.AUCROC.empty",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_بريسيسيون": "metrax.classification_metrics.Precision",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_بريسيسيون_ريبلاك": "metrax.classification_metrics.Precision.replace",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_بريسيسيون_فروم_موديل_اوتبوت": "metrax.classification_metrics.Precision.from_model_output",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_بريسيسيون_كومبوت": "metrax.classification_metrics.Precision.compute",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_بريسيسيون_ميرج": "metrax.classification_metrics.Precision.merge",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_بريسيسيون_يمبتي": "metrax.classification_metrics.Precision.empty",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_ريكال": "metrax.classification_metrics.Recall",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_ريكال_ريبلاك": "metrax.classification_metrics.Recall.replace",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_ريكال_فروم_موديل_اوتبوت": "metrax.classification_metrics.Recall.from_model_output",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_ريكال_كومبوت": "metrax.classification_metrics.Recall.compute",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_ريكال_ميرج": "metrax.classification_metrics.Recall.merge",
    "ميتراكس_كلاسيفيكاتيون_ميتريكس_ريكال_يمبتي": "metrax.classification_metrics.Recall.empty",
    "ميتراكس_نكس_نكس_غلاف_نكس_غلاف": "metrax.nnx.nnx_wrapper.NnxWrapper",
    "ميتراكس_نكس_نكس_غلاف_نكس_غلاف_حدّث": "metrax.nnx.nnx_wrapper.NnxWrapper.update",
    "ميتراكس_نكس_نكس_غلاف_نكس_غلاف_ريسيت": "metrax.nnx.nnx_wrapper.NnxWrapper.reset",
    "ميتراكس_نكس_نكس_غلاف_نكس_غلاف_كومبوت": "metrax.nnx.nnx_wrapper.NnxWrapper.compute",
    "ميتراكس_نكس_نكس_ميتريكس_AUCPR": "metrax.nnx.nnx_metrics.AUCPR",
    "ميتراكس_نكس_نكس_ميتريكس_BLEU": "metrax.nnx.nnx_metrics.BLEU",
    "ميتراكس_نكس_نكس_ميتريكس_DCG_عند_K": "metrax.nnx.nnx_metrics.DCGAtK",
    "ميتراكس_نكس_نكس_ميتريكس_F_بيتا_سكور": "metrax.nnx.nnx_metrics.FBetaScore",
    "ميتراكس_نكس_نكس_ميتريكس_MAE": "metrax.nnx.nnx_metrics.MAE",
    "ميتراكس_نكس_نكس_ميتريكس_MRR": "metrax.nnx.nnx_metrics.MRR",
    "ميتراكس_نكس_نكس_ميتريكس_MSE": "metrax.nnx.nnx_metrics.MSE",
    "ميتراكس_نكس_نكس_ميتريكس_NDCG_عند_K": "metrax.nnx.nnx_metrics.NDCGAtK",
    "ميتراكس_نكس_نكس_ميتريكس_PSNR": "metrax.nnx.nnx_metrics.PSNR",
    "ميتراكس_نكس_نكس_ميتريكس_RMSE": "metrax.nnx.nnx_metrics.RMSE",
    "ميتراكس_نكس_نكس_ميتريكس_SNR": "metrax.nnx.nnx_metrics.SNR",
    "ميتراكس_نكس_نكس_ميتريكس_SSIM": "metrax.nnx.nnx_metrics.SSIM",
    "ميتراكس_نكس_نكس_ميتريكس_WER": "metrax.nnx.nnx_metrics.WER",
    "ميتراكس_نكس_نكس_ميتريكس_اكوراسي": "metrax.nnx.nnx_metrics.Accuracy",
    "ميتراكس_نكس_نكس_ميتريكس_اوكروك": "metrax.nnx.nnx_metrics.AUCROC",
    "ميتراكس_نكس_نكس_ميتريكس_بريسيسيون": "metrax.nnx.nnx_metrics.Precision",
    "ميتراكس_نكس_نكس_ميتريكس_بريسيسيون_عند_K": "metrax.nnx.nnx_metrics.PrecisionAtK",
    "ميتراكس_نكس_نكس_ميتريكس_بيربليكسيتي": "metrax.nnx.nnx_metrics.Perplexity",
    "ميتراكس_نكس_نكس_ميتريكس_ديك": "metrax.nnx.nnx_metrics.Dice",
    "ميتراكس_نكس_نكس_ميتريكس_راوج_L": "metrax.nnx.nnx_metrics.RougeL",
    "ميتراكس_نكس_نكس_ميتريكس_راوج_N": "metrax.nnx.nnx_metrics.RougeN",
    "ميتراكس_نكس_نكس_ميتريكس_رسكواريد": "metrax.nnx.nnx_metrics.RSQUARED",
    "ميتراكس_نكس_نكس_ميتريكس_ريكال": "metrax.nnx.nnx_metrics.Recall",
    "ميتراكس_نكس_نكس_ميتريكس_ريكال_عند_K": "metrax.nnx.nnx_metrics.RecallAtK",
    "ميتراكس_نكس_نكس_ميتريكس_متوسط": "metrax.nnx.nnx_metrics.Average",
    "ميتراكس_نكس_نكس_ميتريكس_متوسط_بريسيسيون_عند_K": "metrax.nnx.nnx_metrics.AveragePrecisionAtK",
    "ميتراكس_نكس_نكس_ميتريكس_يو_U": "metrax.nnx.nnx_metrics.IoU",
    "ميتراكس_نلب_ميتريكس_BLEU": "metrax.nlp_metrics.BLEU",
    "ميتراكس_نلب_ميتريكس_BLEU_ريبلاك": "metrax.nlp_metrics.BLEU.replace",
    "ميتراكس_نلب_ميتريكس_BLEU_فروم_موديل_اوتبوت": "metrax.nlp_metrics.BLEU.from_model_output",
    "ميتراكس_نلب_ميتريكس_BLEU_كومبوت": "metrax.nlp_metrics.BLEU.compute",
    "ميتراكس_نلب_ميتريكس_BLEU_ميرج": "metrax.nlp_metrics.BLEU.merge",
    "ميتراكس_نلب_ميتريكس_BLEU_يمبتي": "metrax.nlp_metrics.BLEU.empty",
    "ميتراكس_نلب_ميتريكس_WER": "metrax.nlp_metrics.WER",
    "ميتراكس_نلب_ميتريكس_WER_ريبلاك": "metrax.nlp_metrics.WER.replace",
    "ميتراكس_نلب_ميتريكس_WER_فروم_موديل_اوتبوت": "metrax.nlp_metrics.WER.from_model_output",
    "ميتراكس_نلب_ميتريكس_بيربليكسيتي": "metrax.nlp_metrics.Perplexity",
    "ميتراكس_نلب_ميتريكس_بيربليكسيتي_ريبلاك": "metrax.nlp_metrics.Perplexity.replace",
    "ميتراكس_نلب_ميتريكس_بيربليكسيتي_فروم_موديل_اوتبوت": "metrax.nlp_metrics.Perplexity.from_model_output",
    "ميتراكس_نلب_ميتريكس_بيربليكسيتي_كومبوت": "metrax.nlp_metrics.Perplexity.compute",
    "ميتراكس_نلب_ميتريكس_بيربليكسيتي_ميرج": "metrax.nlp_metrics.Perplexity.merge",
    "ميتراكس_نلب_ميتريكس_بيربليكسيتي_يمبتي": "metrax.nlp_metrics.Perplexity.empty",
    "ميتراكس_نلب_ميتريكس_راوج_L": "metrax.nlp_metrics.RougeL",
    "ميتراكس_نلب_ميتريكس_راوج_L_ريبلاك": "metrax.nlp_metrics.RougeL.replace",
    "ميتراكس_نلب_ميتريكس_راوج_L_يمبتي": "metrax.nlp_metrics.RougeL.empty",
    "ميتراكس_نلب_ميتريكس_راوج_N": "metrax.nlp_metrics.RougeN",
    "ميتراكس_نلب_ميتريكس_راوج_N_ريبلاك": "metrax.nlp_metrics.RougeN.replace",
    "ميتراكس_نلب_ميتريكس_راوج_N_يمبتي": "metrax.nlp_metrics.RougeN.empty",
    "ميتراكس_نلب_ميتريكس_راوج_أساس": "metrax.nlp_metrics.RougeBase",
    "ميتراكس_نلب_ميتريكس_راوج_أساس_ريبلاك": "metrax.nlp_metrics.RougeBase.replace",
    "ميتراكس_نلب_ميتريكس_راوج_أساس_فروم_موديل_اوتبوت": "metrax.nlp_metrics.RougeBase.from_model_output",
    "ميتراكس_نلب_ميتريكس_راوج_أساس_كومبوت": "metrax.nlp_metrics.RougeBase.compute",
    "ميتراكس_نلب_ميتريكس_راوج_أساس_ميرج": "metrax.nlp_metrics.RougeBase.merge",
    "ميتراكس_نلب_ميتريكس_راوج_أساس_يمبتي": "metrax.nlp_metrics.RougeBase.empty",
    "ميتراكس_يماج_ميتريكس_PSNR": "metrax.image_metrics.PSNR",
    "ميتراكس_يماج_ميتريكس_PSNR_ريبلاك": "metrax.image_metrics.PSNR.replace",
    "ميتراكس_يماج_ميتريكس_PSNR_فروم_موديل_اوتبوت": "metrax.image_metrics.PSNR.from_model_output",
    "ميتراكس_يماج_ميتريكس_SSIM": "metrax.image_metrics.SSIM",
    "ميتراكس_يماج_ميتريكس_SSIM_ريبلاك": "metrax.image_metrics.SSIM.replace",
    "ميتراكس_يماج_ميتريكس_SSIM_فروم_موديل_اوتبوت": "metrax.image_metrics.SSIM.from_model_output",
    "ميتراكس_يماج_ميتريكس_ديك": "metrax.image_metrics.Dice",
    "ميتراكس_يماج_ميتريكس_ديك_ريبلاك": "metrax.image_metrics.Dice.replace",
    "ميتراكس_يماج_ميتريكس_ديك_فروم_موديل_اوتبوت": "metrax.image_metrics.Dice.from_model_output",
    "ميتراكس_يماج_ميتريكس_ديك_كومبوت": "metrax.image_metrics.Dice.compute",
    "ميتراكس_يماج_ميتريكس_ديك_ميرج": "metrax.image_metrics.Dice.merge",
    "ميتراكس_يماج_ميتريكس_ديك_يمبتي": "metrax.image_metrics.Dice.empty",
    "ميتراكس_يماج_ميتريكس_يو_U": "metrax.image_metrics.IoU",
    "ميتراكس_يماج_ميتريكس_يو_U_ريبلاك": "metrax.image_metrics.IoU.replace",
    "ميتراكس_يماج_ميتريكس_يو_U_فروم_موديل_اوتبوت": "metrax.image_metrics.IoU.from_model_output",
}

GOOGLE_METRAX_CONSTS = {
}

IMPORT_MODULES = ['metrax', 'metrax.audio_metrics', 'metrax.base', 'metrax.classification_metrics', 'metrax.image_metrics', 'metrax.logging.protocol', 'metrax.logging.tensorboard_backend', 'metrax.logging.wandb_backend', 'metrax.nlp_metrics', 'metrax.nnx.nnx_metrics', 'metrax.nnx.nnx_wrapper', 'metrax.ranking_metrics', 'metrax.regression_metrics']
IMPORT_CHECK = r"(?<![\w.])(?:metrax)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GOOGLE_METRAX_HELP = [
    "# google_metrax - مكتبة google_metrax للغة APL",
]

_GOOGLE_METRAX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _google_metrax_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GOOGLE_METRAX_CONSTS:
        return GOOGLE_METRAX_CONSTS[word]
    if word in GOOGLE_METRAX_FUNCS:
        return GOOGLE_METRAX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GOOGLE_METRAX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GOOGLE_METRAX_TOKEN.sub(_google_metrax_replace, text)
