from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from typing import Optional

from bot.services.broadcast_audience import BROADCAST_FILTER_LABELS
from database.db_stats import normalize_broadcast_filters

from .admin_misc import back_button, home_button
from bot.utils.premium_emoji import em_btn

BROADCAST_FILTERS = BROADCAST_FILTER_LABELS

def broadcast_main_kb(
    has_message: bool,
    current_filters: object,
    broadcast_in_progress: bool,
    user_count: int,
    content_kind: Optional[str] = None,
) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    msg_status_name = 'check' if has_message else 'cross'
    msg_char = em_btn(msg_status_name, '')['text'].rstrip()
    if content_kind == 'poll':
        content_label = f"📊 Опрос: {msg_char}"
    else:
        content_label = f"✉️ Сообщение: {msg_char}"
    b = em_btn('eye', 'Превью')
    builder.row(
        InlineKeyboardButton(text=content_label, callback_data='broadcast_edit_message'),
        InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='broadcast_preview'),
    )
    selected_filters = set(normalize_broadcast_filters(current_filters))
    for (filter_key, filter_name) in BROADCAST_FILTERS.items():
        indicator_name = 'active' if filter_key in selected_filters else 'inactive'
        ind_char = em_btn(indicator_name, '')['text'].rstrip()
        builder.row(InlineKeyboardButton(text=f'{ind_char} {filter_name}', callback_data=f'broadcast_filter:{filter_key}'))
    if broadcast_in_progress:
        b = em_btn('stop', 'Остановить рассылку')
        builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='broadcast_stop'))
    elif user_count <= 0:
        b = em_btn('cross', 'Нет получателей — рассылка не запустится')
        builder.row(
            InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='broadcast_empty_audience'),
        )
    else:
        b = em_btn('rocket', f'Начать рассылку ({user_count} чел.)')
        builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='broadcast_start'))
    builder.row(InlineKeyboardButton(text='─────────────────', callback_data='noop'))
    b = em_btn('bell', 'Настройки автоуведомлений')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='broadcast_notifications'))
    builder.row(back_button('admin_marketing'), home_button())
    return builder.as_markup()

def _legacy_broadcast_confirm_kb(user_count: int) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('check', f'Да, разослать ({user_count} чел.)')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='broadcast_confirm'))
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_broadcast'))
    return builder.as_markup()

def broadcast_confirm_kb(user_count: int, token: str = "") -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    callback_data = f"broadcast_confirm:{token}" if token else "broadcast_confirm"
    b = em_btn('check', f'Разослать {user_count}')
    builder.row(
        InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=callback_data),
    )
    b = em_btn('cancel', 'Отмена')
    builder.row(
        InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data="admin_broadcast"),
    )
    return builder.as_markup()


def broadcast_editor_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b1 = em_btn('eye', 'Превью')
    b2 = em_btn('save', 'Сохранить')
    builder.row(
        InlineKeyboardButton(text=b1['text'], icon_custom_emoji_id=b1['icon_custom_emoji_id'], callback_data="broadcast_editor_preview"),
        InlineKeyboardButton(text=b2['text'], icon_custom_emoji_id=b2['icon_custom_emoji_id'], callback_data="broadcast_editor_save"),
    )
    b = em_btn('rocket', 'К запуску')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data="broadcast_editor_launch"))
    b = em_btn('exit', 'Выйти')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data="broadcast_editor_exit"))
    return builder.as_markup()


def broadcast_editor_dirty_exit_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('save', 'Сохранить и выйти')
    builder.row(
        InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data="broadcast_editor_exit_save"),
    )
    b = em_btn('trash', 'Выйти без сохранения')
    builder.row(
        InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data="broadcast_editor_exit_discard"),
    )
    b = em_btn('continue', 'Продолжить')
    builder.row(
        InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data="broadcast_editor_exit_continue"),
    )
    return builder.as_markup()


def broadcast_stop_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('stop', 'Остановить рассылку')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='broadcast_stop'))
    return builder.as_markup()


def broadcast_poll_mode_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('clean', 'Начать с нуля')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='broadcast_poll_mode:clean'))
    b = em_btn('stats', 'Сохранить голоса')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='broadcast_poll_mode:preserve'))
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_broadcast'))
    return builder.as_markup()


def broadcast_result_kb(poll_close_callback: Optional[str] = None) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    if poll_close_callback:
        b = em_btn('stop', 'Закрыть опрос')
        builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=poll_close_callback))
    builder.row(home_button())
    return builder.as_markup()

def broadcast_notifications_kb(days: int) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('calendar', f'За сколько дней: {days}')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='broadcast_notify_days'))
    b = em_btn('text', 'Текст уведомления')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='broadcast_notify_text'))
    builder.row(back_button('admin_broadcast'), home_button())
    return builder.as_markup()

def broadcast_back_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_broadcast'))
    return builder.as_markup()

def broadcast_notify_back_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='broadcast_notifications'))
    return builder.as_markup()
