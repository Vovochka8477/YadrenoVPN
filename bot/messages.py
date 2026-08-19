"""
Bot text messages.
"""
from bot.utils.premium_emoji import em

MISSING_TARIFF_MESSAGE = (
    em('warning') + " К сожалению, оплаченный вами тариф не был обнаружен или был удален. "
    "Обратитесь в поддержку для уточнения и разъяснения обстоятельств."
)
