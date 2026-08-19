from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from typing import List, Dict, Any, Optional

from bot.utils.telegram_links import build_telegram_link
from bot.utils.premium_emoji import em_btn


def state_pair_buttons(
    is_left_active: bool,
    left_text: str,
    left_callback: str,
    right_text: str,
    right_callback: str,
    *,
    left_active_emoji: str = 'active',
    right_active_emoji: str = 'error_red',
):
    """Returns two status buttons with an active and an inactive indicator."""
    left_name = left_active_emoji if is_left_active else 'inactive'
    right_name = 'inactive' if is_left_active else right_active_emoji
    left_id = em_btn(left_name, left_text)
    right_id = em_btn(right_name, right_text)
    return (
        InlineKeyboardButton(text=left_id['text'], icon_custom_emoji_id=left_id['icon_custom_emoji_id'], callback_data=left_callback),
        InlineKeyboardButton(text=right_id['text'], icon_custom_emoji_id=right_id['icon_custom_emoji_id'], callback_data=right_callback),
    )

def back_button(callback: str='back') -> InlineKeyboardButton:
    """'Back' button."""
    b = em_btn('prev', 'Назад')
    return InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=callback)

def home_button() -> InlineKeyboardButton:
    """'Home' button."""
    b = em_btn('house', 'На главную')
    return InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='start')

def cancel_button() -> InlineKeyboardButton:
    """'Cancel' button."""
    b = em_btn('cancel', 'Отмена')
    return InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_servers')

def cancel_kb(callback_data: str) -> InlineKeyboardMarkup:
    """Keyboard with 'Cancel' button."""
    builder = InlineKeyboardBuilder()
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=callback_data))
    return builder.as_markup()

def back_and_home_kb(back_callback: str='back') -> InlineKeyboardMarkup:
    """Keyboard with 'Back' and 'Home' buttons."""
    builder = InlineKeyboardBuilder()
    builder.row(back_button(back_callback), home_button())
    return builder.as_markup()

def home_only_kb() -> InlineKeyboardMarkup:
    """Keyboard with only 'Home' button."""
    builder = InlineKeyboardBuilder()
    builder.row(home_button())
    return builder.as_markup()

def admin_main_menu_kb() -> InlineKeyboardMarkup:
    """Main menu of the admin panel."""
    builder = InlineKeyboardBuilder()
    b1 = em_btn('server', 'Сервера')
    b2 = em_btn('payment', 'Оплаты')
    builder.row(
        InlineKeyboardButton(text=b1['text'], icon_custom_emoji_id=b1['icon_custom_emoji_id'], callback_data='admin_servers'),
        InlineKeyboardButton(text=b2['text'], icon_custom_emoji_id=b2['icon_custom_emoji_id'], callback_data='admin_payments'),
    )
    b3 = em_btn('users', 'Пользователи')
    b4 = em_btn('megaphone', 'Маркетинг')
    builder.row(
        InlineKeyboardButton(text=b3['text'], icon_custom_emoji_id=b3['icon_custom_emoji_id'], callback_data='admin_users'),
        InlineKeyboardButton(text=b4['text'], icon_custom_emoji_id=b4['icon_custom_emoji_id'], callback_data='admin_marketing'),
    )
    b5 = em_btn('settings', 'Настройки бота')
    b6 = em_btn('extension', 'Расширения')
    builder.row(
        InlineKeyboardButton(text=b5['text'], icon_custom_emoji_id=b5['icon_custom_emoji_id'], callback_data='admin_bot_settings'),
        InlineKeyboardButton(text=b6['text'], icon_custom_emoji_id=b6['icon_custom_emoji_id'], callback_data='admin_extensions_diagnostics'),
    )
    b7 = em_btn('tool', 'Кастомизация YadrenoVPN')
    builder.row(
        InlineKeyboardButton(
            text=b7['text'],
            icon_custom_emoji_id=b7['icon_custom_emoji_id'],
            callback_data='admin_yadreno_customization',
            style='primary',
        )
    )
    b8 = em_btn('admin_bot', 'Yadreno Admin')
    builder.row(
        InlineKeyboardButton(
            text=b8['text'],
            icon_custom_emoji_id=b8['icon_custom_emoji_id'],
            callback_data='admin_yadreno',
            style='primary',
        )
    )
    b9 = em_btn('heart', 'Поддержка автора')
    builder.row(InlineKeyboardButton(text=b9['text'], icon_custom_emoji_id=b9['icon_custom_emoji_id'], callback_data='admin_author_support', style='success'))
    builder.row(home_button())
    return builder.as_markup()

def marketing_menu_kb() -> InlineKeyboardMarkup:
    """Menu of marketing tools."""
    builder = InlineKeyboardBuilder()
    b1 = em_btn('announce', 'Рассылка')
    builder.row(InlineKeyboardButton(text=b1['text'], icon_custom_emoji_id=b1['icon_custom_emoji_id'], callback_data='admin_broadcast'))
    b2 = em_btn('link', 'Реферальная система')
    builder.row(InlineKeyboardButton(text=b2['text'], icon_custom_emoji_id=b2['icon_custom_emoji_id'], callback_data='admin_referral'))
    b3 = em_btn('promo', 'Промокоды')
    builder.row(InlineKeyboardButton(text=b3['text'], icon_custom_emoji_id=b3['icon_custom_emoji_id'], callback_data='admin_promocodes'))
    b4 = em_btn('coupon', 'Купоны')
    builder.row(InlineKeyboardButton(text=b4['text'], icon_custom_emoji_id=b4['icon_custom_emoji_id'], callback_data='admin_coupons'))
    builder.row(back_button('admin_panel'), home_button())
    return builder.as_markup()

def admin_logs_menu_kb() -> InlineKeyboardMarkup:
    """Log download menu."""
    builder = InlineKeyboardBuilder()
    b1 = em_btn('log', 'Полный лог')
    b2 = em_btn('warning', 'Ошибки')
    builder.row(
        InlineKeyboardButton(text=b1['text'], icon_custom_emoji_id=b1['icon_custom_emoji_id'], callback_data='admin_download_log_full'),
        InlineKeyboardButton(text=b2['text'], icon_custom_emoji_id=b2['icon_custom_emoji_id'], callback_data='admin_download_log_errors'),
    )
    b3 = em_btn('send', 'Отправить в Ядрёно Админ')
    builder.row(InlineKeyboardButton(text=b3['text'], icon_custom_emoji_id=b3['icon_custom_emoji_id'], callback_data='admin_send_log_to_yadreno'))
    b4 = em_btn('clean', 'Очистить логи')
    builder.row(InlineKeyboardButton(text=b4['text'], icon_custom_emoji_id=b4['icon_custom_emoji_id'], callback_data='admin_clear_logs_confirm'))
    builder.row(back_button('admin_bot_settings'), home_button())
    return builder.as_markup()

def stop_bot_confirm_kb() -> InlineKeyboardMarkup:
    """Bot stop confirmation keyboard."""
    builder = InlineKeyboardBuilder()
    b1 = em_btn('check', 'Точно остановить')
    builder.row(InlineKeyboardButton(text=b1['text'], icon_custom_emoji_id=b1['icon_custom_emoji_id'], callback_data='admin_stop_bot_confirm'))
    b2 = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b2['text'], icon_custom_emoji_id=b2['icon_custom_emoji_id'], callback_data='admin_bot_settings'))
    return builder.as_markup()

def force_overwrite_confirm_kb() -> InlineKeyboardMarkup:
    """Forced overwrite confirmation keypad."""
    builder = InlineKeyboardBuilder()
    b1 = em_btn('check', 'Да, перезаписать')
    builder.row(InlineKeyboardButton(text=b1['text'], icon_custom_emoji_id=b1['icon_custom_emoji_id'], callback_data='admin_force_overwrite_confirm'))
    b2 = em_btn('cross', 'Нет, отмена')
    builder.row(InlineKeyboardButton(text=b2['text'], icon_custom_emoji_id=b2['icon_custom_emoji_id'], callback_data='admin_bot_settings'))
    return builder.as_markup()

def update_confirm_kb(
    has_updates: bool = True,
    has_blocking: bool = False,
    is_beta_only: bool = False,
    has_rollback_points: bool = False,
) -> InlineKeyboardMarkup:
    """Bot update confirmation keyboard."""
    builder = InlineKeyboardBuilder()
    if has_updates:
        if has_blocking:
            b = em_btn('check', 'Обновить и перезапустить')
            builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_update_bot_confirm'))
        elif is_beta_only:
            b = em_btn('test', 'Накатить бета версию')
            builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_update_bot_confirm'))
        else:
            b = em_btn('check', 'Обновить и перезапустить')
            builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_update_bot_confirm'))

    if has_rollback_points:
        b = em_btn('rollback', 'Откатить обновление')
        builder.row(
            InlineKeyboardButton(
                text=b['text'],
                icon_custom_emoji_id=b['icon_custom_emoji_id'],
                callback_data='admin_update_rollback',
            )
        )
    
    b = em_btn('warning', 'Принудительно перезаписать')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_force_overwrite_confirm'))
    
    if has_updates:
        b = em_btn('cancel', 'Отмена')
        builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_bot_settings'))
    else:
        builder.row(back_button('admin_bot_settings'))
    return builder.as_markup()


def update_rollback_entry_kb(
    *,
    has_rollback_points: bool,
    back_callback: str = 'admin_bot_settings',
) -> InlineKeyboardMarkup:
    """Navigation for update error or blocked screens."""
    builder = InlineKeyboardBuilder()
    if has_rollback_points:
        b = em_btn('rollback', 'Откатить обновление')
        builder.row(
            InlineKeyboardButton(
                text=b['text'],
                icon_custom_emoji_id=b['icon_custom_emoji_id'],
                callback_data='admin_update_rollback',
            )
        )
    builder.row(back_button(back_callback), home_button())
    return builder.as_markup()


def update_rollback_points_kb(points: List[Any]) -> InlineKeyboardMarkup:
    """Build the list of available pre-update rollback points."""
    builder = InlineKeyboardBuilder()
    for point in points:
        created = point.created_at.astimezone()
        eid, echar = '5775896410780079073', '🕓'
        text = (
            f'{echar} {point.display_release} · '
            f'{point.source_short_commit} · {created:%d.%m %H:%M}'
        )
        builder.row(
            InlineKeyboardButton(
                text=text,
                icon_custom_emoji_id=eid,
                callback_data=f'admin_rb_pick:{point.snapshot_id}',
            )
        )
    builder.row(back_button('admin_update_bot'), home_button())
    return builder.as_markup()


def update_rollback_confirm_kb(snapshot_id: str) -> InlineKeyboardMarkup:
    """Confirmation keyboard for a selected update rollback point."""
    builder = InlineKeyboardBuilder()
    b = em_btn('rollback', 'Подтвердить откат')
    builder.row(
        InlineKeyboardButton(
            text=b['text'],
            icon_custom_emoji_id=b['icon_custom_emoji_id'],
            callback_data=f'admin_rb_go:{snapshot_id}',
        )
    )
    builder.row(back_button('admin_update_rollback'), home_button())
    return builder.as_markup()

def author_support_kb() -> InlineKeyboardMarkup:
    """Keyboard for author support screen."""
    builder = InlineKeyboardBuilder()
    b1 = em_btn('card', 'Карты РФ')
    b2 = em_btn('balance', 'USDT')
    builder.row(
        InlineKeyboardButton(text=b1['text'], icon_custom_emoji_id=b1['icon_custom_emoji_id'], url='https://yoomoney.ru/fundraise/1GJ73GGRJBC.260318'),
        InlineKeyboardButton(text=b2['text'], icon_custom_emoji_id=b2['icon_custom_emoji_id'], url=build_telegram_link('Ya_SellerBot', 'item-40')),
    )
    builder.row(back_button('admin_panel'), home_button())
    return builder.as_markup()
