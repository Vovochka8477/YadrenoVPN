from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from typing import List, Dict, Any, Optional

from .admin_misc import back_button, home_button, cancel_button
from bot.utils.premium_emoji import em_btn


def _tariff_price_text(tariff: Dict[str, Any]) -> str:
    from bot.services.money import format_money_minor

    price_minor = tariff.get('price_minor')
    if price_minor is None:
        price_minor = int(float(tariff.get('price_rub') or 0) * 100)
    return format_money_minor(
        price_minor,
        tariff.get('base_currency') or 'RUB',
    )

def tariffs_list_kb(tariffs: List[Dict[str, Any]], include_hidden: bool=True) -> InlineKeyboardMarkup:
    from database.requests import get_groups_count, get_all_groups
    builder = InlineKeyboardBuilder()
    b = em_btn('plus', 'Добавить тариф')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_tariff_add'))
    groups_count = get_groups_count()
    if groups_count > 1:
        groups = {g['id']: g['name'] for g in get_all_groups()}
        grouped_tariffs = {}
        for t in tariffs:
            g_id = t.get('group_id', 1)
            if g_id not in grouped_tariffs:
                grouped_tariffs[g_id] = []
            grouped_tariffs[g_id].append(t)
        for (g_id, t_list) in grouped_tariffs.items():
            g_name = groups.get(g_id, 'Основная')
            eid, echar = '5870528606328852614', '📂⬇'
            builder.row(InlineKeyboardButton(text=f'{echar} {g_name}', icon_custom_emoji_id=eid, callback_data='noop'))
            for tariff in t_list:
                status_name = 'active' if tariff.get('is_active') else 'inactive'
                s_btn = em_btn(status_name, '')
                text = f"  {s_btn['text'].rstrip()} {tariff['name']} — {_tariff_price_text(tariff)}"
                builder.row(InlineKeyboardButton(text=text, callback_data=f"admin_tariff_view:{tariff['id']}"))
    else:
        for tariff in tariffs:
            status_name = 'active' if tariff.get('is_active') else 'inactive'
            s_btn = em_btn(status_name, '')
            text = f"{s_btn['text'].rstrip()} {tariff['name']} — {_tariff_price_text(tariff)}"
            builder.row(InlineKeyboardButton(text=text, callback_data=f"admin_tariff_view:{tariff['id']}"))
    builder.row(back_button('admin_payments'), home_button())
    return builder.as_markup()

def tariff_view_kb(tariff_id: int, is_active: bool, show_group_button: bool=False) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('edit', 'Изменить')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_tariff_edit:{tariff_id}'))
    if is_active:
        b = em_btn('hide', 'Скрыть')
    else:
        b = em_btn('show', 'Показать')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_tariff_toggle:{tariff_id}'))
    if show_group_button:
        b = em_btn('folder', 'Изменить группу')
        builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_tariff_change_group:{tariff_id}'))
    builder.row(back_button('admin_tariffs'), home_button())
    return builder.as_markup()

def add_tariff_step_kb(step: int, total_steps: int) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_tariffs'))
    return builder.as_markup()

def add_tariff_confirm_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('check', 'Сохранить')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_tariff_add_save'))
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_tariffs'))
    return builder.as_markup()

def edit_tariff_kb(current_param: int, total_params: int) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    nav_buttons = []
    if current_param > 0:
        b = em_btn('prev', 'Пред.')
        nav_buttons.append(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_tariff_edit_prev'))
    else:
        nav_buttons.append(InlineKeyboardButton(text='—', callback_data='noop'))
    if current_param < total_params - 1:
        b = em_btn('next', 'След.')
        nav_buttons.append(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_tariff_edit_next'))
    else:
        nav_buttons.append(InlineKeyboardButton(text='—', callback_data='noop'))
    builder.row(*nav_buttons)
    b = em_btn('check', 'Готово')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_tariff_edit_done'))
    return builder.as_markup()
