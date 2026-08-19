from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from typing import List, Dict, Any, Optional

from .admin_misc import back_button, home_button, cancel_button
from bot.utils.premium_emoji import em_btn

def groups_list_kb(groups: List[Dict[str, Any]]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('plus', 'Добавить группу')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_group_add'))
    for group in groups:
        b = em_btn('folder', group['name'])
        row_buttons = [InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f"admin_group_view:{group['id']}")]
        if len(groups) > 1:
            row_buttons.append(InlineKeyboardButton(text='⬆️', callback_data=f"admin_group_up:{group['id']}"))
        builder.row(*row_buttons)
    builder.row(back_button('admin_payments'), home_button())
    return builder.as_markup()

def group_view_kb(
    group_id: int,
    monthly_traffic_reset_enabled: bool = False,
) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    reset_name = 'active' if monthly_traffic_reset_enabled else 'inactive'
    b = em_btn(reset_name, 'Автосброс трафика 1-го числа')
    builder.row(InlineKeyboardButton(
        text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
        callback_data=f'admin_group_monthly_reset:{group_id}',
    ))
    b = em_btn('edit', 'Переименовать')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_group_edit:{group_id}'))
    if group_id != 1:
        b = em_btn('trash', 'Удалить группу')
        builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_group_delete:{group_id}'))
    builder.row(back_button('admin_groups'), home_button())
    return builder.as_markup()

def group_delete_confirm_kb(group_id: int) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('check', 'Да, удалить')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_group_delete_confirm:{group_id}'))
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_group_view:{group_id}'))
    return builder.as_markup()

def group_select_kb(groups: List[Dict[str, Any]], callback_prefix: str, back_callback: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for group in groups:
        b = em_btn('folder', group['name'])
        builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f"{callback_prefix}:{group['id']}"))
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=back_callback))
    return builder.as_markup()
