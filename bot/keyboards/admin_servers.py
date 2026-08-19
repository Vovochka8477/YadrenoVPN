from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from typing import List, Dict, Any, Optional

from .admin_misc import back_button, home_button, cancel_button
from bot.utils.premium_emoji import em_btn

def servers_list_kb(servers: List[Dict[str, Any]]) -> InlineKeyboardMarkup:
    from database.requests import get_groups_count, get_all_groups, get_server_group_ids
    builder = InlineKeyboardBuilder()
    b = em_btn('refresh', 'Обновить')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_servers_refresh'))
    b = em_btn('plus', 'Добавить сервер')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_server_add'))
    groups_count = get_groups_count()
    if groups_count > 1:
        all_groups_list = get_all_groups()
        grouped_servers = {}
        for s in servers:
            g_ids = get_server_group_ids(s['id'])
            if not g_ids:
                g_ids = [1]
            for g_id in g_ids:
                if g_id not in grouped_servers:
                    grouped_servers[g_id] = []
                grouped_servers[g_id].append(s)
        
        for group in all_groups_list:
            g_id = group['id']
            if g_id in grouped_servers and grouped_servers[g_id]:
                g_name = group['name']
                eid, echar = '5870528606328852614', '📂⬇'
                builder.row(InlineKeyboardButton(text=f'{echar} {g_name}', icon_custom_emoji_id=eid, callback_data='noop'))
                for server in grouped_servers[g_id]:
                    status_name = 'active' if server.get('is_active') else 'error_red'
                    s_id, s_char = em_btn(status_name, server['name'])['icon_custom_emoji_id'], em_btn(status_name, server['name'])['text']
                    builder.row(InlineKeyboardButton(text=f"  {s_char}", icon_custom_emoji_id=s_id, callback_data=f"admin_server_view:{server['id']}"))
    else:
        for server in servers:
            status_name = 'active' if server.get('is_active') else 'error_red'
            btn = em_btn(status_name, server['name'])
            builder.row(InlineKeyboardButton(text=btn['text'], icon_custom_emoji_id=btn['icon_custom_emoji_id'], callback_data=f"admin_server_view:{server['id']}"))
    builder.row(back_button('admin_panel'), home_button())
    return builder.as_markup()

def server_view_kb(server_id: int, is_active: bool, show_group_button: bool=False) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('edit', 'Изменить настройки')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_server_edit:{server_id}'))
    if is_active:
        b = em_btn('pause', 'Деактивировать')
    else:
        b = em_btn('refresh', 'Активировать')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_server_toggle:{server_id}'))
    if show_group_button:
        b = em_btn('folder', 'Изменить группу')
        builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_server_change_group:{server_id}'))
    b = em_btn('trash', 'Удалить сервер')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_server_delete:{server_id}'))
    builder.row(back_button('admin_servers'), home_button())
    return builder.as_markup()

def server_groups_kb(server_id: int, all_groups: List[Dict[str, Any]], selected_group_ids: List[int]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for group in all_groups:
        is_selected = group['id'] in selected_group_ids
        name = 'check' if is_selected else 'unchecked'
        btn = em_btn(name, group['name'])
        builder.row(InlineKeyboardButton(text=btn['text'], icon_custom_emoji_id=btn['icon_custom_emoji_id'], callback_data=f"admin_server_toggle_group:{server_id}:{group['id']}"))
    builder.row(back_button(f'admin_server_view:{server_id}'))
    return builder.as_markup()

def add_server_step_kb(step: int, total_steps: int=6) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    buttons = []
    if step > 1:
        b = em_btn('prev', 'Назад')
        buttons.append(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_server_add_back'))
    b = em_btn('cancel', 'Отмена')
    buttons.append(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_servers'))
    builder.row(*buttons)
    return builder.as_markup()


def add_server_auth_method_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b1 = em_btn('token', 'По API-ключу')
    b2 = em_btn('user', 'Логин и пароль')
    builder.row(
        InlineKeyboardButton(text=b1['text'], icon_custom_emoji_id=b1['icon_custom_emoji_id'], callback_data='admin_server_auth_api_token'),
        InlineKeyboardButton(text=b2['text'], icon_custom_emoji_id=b2['icon_custom_emoji_id'], callback_data='admin_server_auth_login_password'),
    )
    builder.row(back_button('admin_servers'), home_button())
    return builder.as_markup()

def add_server_confirm_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('check', 'Сохранить')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_server_add_save'))
    b1 = em_btn('prev', 'Назад')
    b2 = em_btn('cancel', 'Отмена')
    builder.row(
        InlineKeyboardButton(text=b1['text'], icon_custom_emoji_id=b1['icon_custom_emoji_id'], callback_data='admin_server_add_back'),
        InlineKeyboardButton(text=b2['text'], icon_custom_emoji_id=b2['icon_custom_emoji_id'], callback_data='admin_servers'),
    )
    return builder.as_markup()

def add_server_test_failed_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('refresh', 'Проверить снова')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_server_add_test'))
    b1 = em_btn('prev', 'Назад')
    b2 = em_btn('cancel', 'Отмена')
    builder.row(
        InlineKeyboardButton(text=b1['text'], icon_custom_emoji_id=b1['icon_custom_emoji_id'], callback_data='admin_server_add_back'),
        InlineKeyboardButton(text=b2['text'], icon_custom_emoji_id=b2['icon_custom_emoji_id'], callback_data='admin_servers'),
    )
    return builder.as_markup()

def edit_server_kb(current_param: int, total_params: int=6) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    nav_buttons = []
    if current_param > 0:
        b = em_btn('prev', 'Пред.')
        nav_buttons.append(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_server_edit_prev'))
    else:
        nav_buttons.append(InlineKeyboardButton(text='—', callback_data='noop'))
    if current_param < total_params - 1:
        b = em_btn('next', 'След.')
        nav_buttons.append(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_server_edit_next'))
    else:
        nav_buttons.append(InlineKeyboardButton(text='—', callback_data='noop'))
    builder.row(*nav_buttons)
    b = em_btn('check', 'Готово')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_server_edit_done'))
    return builder.as_markup()

def confirm_delete_kb(server_id: int) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('check', 'Да, удалить')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_server_delete_confirm:{server_id}'))
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_server_view:{server_id}'))
    return builder.as_markup()
