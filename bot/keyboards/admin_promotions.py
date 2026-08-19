from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from bot.utils.premium_emoji import em_btn
from bot.keyboards.admin_misc import (
    back_button,
    home_button,
    state_pair_buttons,
)


def promocodes_list_kb(promocodes: list[dict]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('plus', 'Добавить')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data="admin_promocode_add"))
    for promo in promocodes[:20]:
        status = "🟢" if promo.get("is_active") else "⚪"
        builder.row(
            InlineKeyboardButton(
                text=f"{status} {promo['code']}",
                callback_data=f"admin_promocode_view:{promo['id']}",
            )
        )
    builder.row(back_button("admin_marketing"), home_button())
    return builder.as_markup()


def promocode_detail_kb(promo: dict) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    status_text = "🟢 Включено" if promo.get("is_active") else "⚪ Выключено"
    builder.row(InlineKeyboardButton(text=status_text, callback_data=f"admin_promocode_toggle:{promo['id']}"))
    b = em_btn('stats', 'Размер скидки')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f"admin_promocode_edit_discount:{promo['id']}"))
    b = em_btn('timer', 'Срок действия')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f"admin_promocode_edit_expires:{promo['id']}"))
    b = em_btn('number', 'Лимит активаций')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f"admin_promocode_edit_limit:{promo['id']}"))
    builder.row(back_button("admin_promocodes"), home_button())
    return builder.as_markup()


def coupons_menu_kb(
    purchase_enabled: bool,
    lapsed_enabled: bool,
) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    purchase_status = "🟢" if purchase_enabled else "⚪"
    lapsed_status = "🟢" if lapsed_enabled else "⚪"
    builder.row(
        InlineKeyboardButton(
            text=f"{purchase_status} Автовыдача при покупке",
            callback_data="admin_coupons_purchase",
        )
    )
    builder.row(
        InlineKeyboardButton(
            text=f"{lapsed_status} Автовыдача не продлившим ключ",
            callback_data="admin_coupons_lapsed",
        )
    )
    b = em_btn('dice', 'Сгенерировать')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data="admin_coupons_generate"))
    builder.row(back_button("admin_marketing"), home_button())
    return builder.as_markup()


def coupon_purchase_settings_kb(
    enabled: bool,
    discount_percent: int,
    lifetime_days: int,
) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(*state_pair_buttons(
        enabled,
        "Включено",
        "admin_coupons_purchase_set:1",
        "Выключено",
        "admin_coupons_purchase_set:0",
    ))
    b = em_btn('stats', f'Размер скидки: {discount_percent}%')
    builder.row(
        InlineKeyboardButton(
            text=b['text'],
            icon_custom_emoji_id=b['icon_custom_emoji_id'],
            callback_data="admin_coupons_setting:purchase:discount",
        )
    )
    b = em_btn('timer', f'Время жизни: {lifetime_days} дн.')
    builder.row(
        InlineKeyboardButton(
            text=b['text'],
            icon_custom_emoji_id=b['icon_custom_emoji_id'],
            callback_data="admin_coupons_setting:purchase:lifetime",
        )
    )
    builder.row(
        back_button("admin_coupons"),
        home_button(),
    )
    return builder.as_markup()


def coupon_lapsed_settings_kb(
    enabled: bool,
    discount_percent: int,
    lifetime_days: int,
    delay_days: int,
) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(*state_pair_buttons(
        enabled,
        "Включено",
        "admin_coupons_lapsed_set:1",
        "Выключено",
        "admin_coupons_lapsed_set:0",
    ))
    b = em_btn('stats', f'Размер скидки: {discount_percent}%')
    builder.row(
        InlineKeyboardButton(
            text=b['text'],
            icon_custom_emoji_id=b['icon_custom_emoji_id'],
            callback_data="admin_coupons_setting:lapsed:discount",
        )
    )
    b = em_btn('timer', f'Время жизни: {lifetime_days} дн.')
    builder.row(
        InlineKeyboardButton(
            text=b['text'],
            icon_custom_emoji_id=b['icon_custom_emoji_id'],
            callback_data="admin_coupons_setting:lapsed:lifetime",
        )
    )
    b = em_btn('calendar', f'Отправлять через: {delay_days} дн.')
    builder.row(
        InlineKeyboardButton(
            text=b['text'],
            icon_custom_emoji_id=b['icon_custom_emoji_id'],
            callback_data="admin_coupons_setting:lapsed:delay",
        )
    )
    builder.row(
        back_button("admin_coupons"),
        home_button(),
    )
    return builder.as_markup()


def promotion_cancel_kb(back_callback: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=back_callback))
    return builder.as_markup()
