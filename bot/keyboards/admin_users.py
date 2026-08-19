from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from typing import List, Dict, Any, Optional

from .admin_misc import back_button, home_button, cancel_button
from bot.utils.premium_emoji import em_btn, em_plain

USERS_FILTERS = {'all': '👤 Все', 'active': '✅ Активные', 'inactive': '❌ Неактивные', 'never_paid': '🆕 Новые', 'expired': '🚫 Истёкшие', 'bot_blocked': '📵 Бот заблокирован'}

def users_menu_kb(stats: Dict[str, int]) -> InlineKeyboardMarkup:
    """
    Main menu of the users section.
    
    Args:
        stats: User statistics by filters
    """
    builder = InlineKeyboardBuilder()
    b = em_btn('paste', f"Все пользователи ({stats.get('total', 0)})")
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_users_list'))
    b = em_btn('scan', 'Выбрать пользователя')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_users_select'))
    b = em_btn('send', 'Выгрузить в панель (БД → Панель)')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_sync_db_to_panel'))
    b = em_btn('receive', 'Загрузить из панели (Панель → БД)')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_sync_panel_to_db'))
    b = em_btn('trash', 'Синхронизация удалённых')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_sync_deleted_menu'))
    builder.row(back_button('admin_panel'), home_button())
    return builder.as_markup()


def manual_sync_preview_kb(direction: str, token: str) -> InlineKeyboardMarkup:
    """Confirmation keyboard for a previously calculated manual sync preview."""
    builder = InlineKeyboardBuilder()
    b = em_btn('check', 'Применить изменения')
    builder.row(InlineKeyboardButton(
        text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
        callback_data=f'admin_sync_apply:{direction}:{token}',
    ))
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(
        text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
        callback_data=f'admin_sync_cancel:{token}',
    ))
    builder.row(back_button('admin_users'), home_button())
    return builder.as_markup()


def _user_list_button_text(user: Dict[str, Any]) -> str:
    """Builds a compact user label for the admin user list."""
    username = str(user.get('username') or '').strip()
    telegram_id = user.get('telegram_id')
    identifier = f'@{username}' if username else f'ID: {telegram_id}'
    name_parts = [
        ' '.join(str(user.get(field) or '').split())
        for field in ('first_name', 'last_name')
    ]
    display_name = ' '.join(part for part in name_parts if part)
    text = f'{identifier} = {display_name}' if display_name else identifier
    if len(text) <= 64:
        return text
    return f'{text[:63].rstrip()}…'


def users_list_kb(users: List[Dict[str, Any]], page: int, total_pages: int, current_filter: str='all') -> InlineKeyboardMarkup:
    """
    User list keyboard with pagination and filters.
    
    Args:
        users: List of users on the current page
        page: Current page number (starting from 0)
        total_pages: Total number of pages
        current_filter: Current filter
    """
    builder = InlineKeyboardBuilder()
    filter_buttons = []
    for (filter_key, filter_name) in USERS_FILTERS.items():
        text = f'🔹{filter_name}' if filter_key == current_filter else filter_name
        filter_buttons.append(InlineKeyboardButton(text=text, callback_data=f'admin_users_filter:{filter_key}'))
    builder.row(*filter_buttons[:3])
    builder.row(*filter_buttons[3:])
    for user in users:
        telegram_id = user.get('telegram_id')
        text = _user_list_button_text(user)
        builder.row(InlineKeyboardButton(text=text, callback_data=f'admin_user_view:{telegram_id}'))
    if total_pages > 1:
        nav_buttons = []
        if page > 0:
            nav_buttons.append(InlineKeyboardButton(text='◀️', callback_data=f'admin_users_page:{page - 1}'))
        nav_buttons.append(InlineKeyboardButton(text=f'{page + 1}/{total_pages}', callback_data='noop'))
        if page < total_pages - 1:
            nav_buttons.append(InlineKeyboardButton(text='▶️', callback_data=f'admin_users_page:{page + 1}'))
        builder.row(*nav_buttons)
    builder.row(back_button('admin_users'), home_button())
    return builder.as_markup()

def user_view_kb(telegram_id: int, vpn_keys: List[Dict[str, Any]], is_banned: bool, balance_cents: int=0, referral_coefficient: float=1.0) -> InlineKeyboardMarkup:
    """
    User view keyboard.
    
    Args:
        telegram_id: Telegram user ID
        vpn_keys: List of user's VPN keys
        is_banned: Whether the user is banned
        balance_cents: Balance in current base-currency minor units
        referral_coefficient: Referral coefficient
    """
    builder = InlineKeyboardBuilder()
    for key in vpn_keys:
        key_id = key['id']
        key_name = key.get('custom_name') or f'Ключ #{key_id}'
        b = em_btn('key', key_name)
        builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_key_view:{key_id}'))
    b = em_btn('plus', 'Добавить ключ')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_user_add_key:{telegram_id}'))
    b = em_btn('chat', 'Написать')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_support_start:{telegram_id}'))
    from bot.services.money import format_money_minor
    from database.requests import get_base_currency

    balance_text = format_money_minor(balance_cents, get_base_currency())
    b_bal = em_btn('balance', f'Баланс: {balance_text}')
    b_add = em_btn('plus', 'Пополнить')
    b_sub = em_btn('minus', 'Списать')
    builder.row(
        InlineKeyboardButton(text=b_bal['text'], icon_custom_emoji_id=b_bal['icon_custom_emoji_id'], callback_data=f'admin_user_balance:{telegram_id}'),
        InlineKeyboardButton(text=b_add['text'], icon_custom_emoji_id=b_add['icon_custom_emoji_id'], callback_data=f'admin_user_balance_add:{telegram_id}'),
        InlineKeyboardButton(text=b_sub['text'], icon_custom_emoji_id=b_sub['icon_custom_emoji_id'], callback_data=f'admin_user_balance_deduct:{telegram_id}'),
    )
    b = em_btn('coefficient', f'Реферальный коэффициент: {referral_coefficient}x')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_user_coefficient:{telegram_id}'))
    if is_banned:
        b = em_btn('check', 'Разблокировать')
    else:
        b = em_btn('banned', 'Заблокировать')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_user_toggle_ban:{telegram_id}'))
    builder.row(back_button('admin_users_list'), home_button())
    return builder.as_markup()

def user_ban_confirm_kb(telegram_id: int, is_banned: bool) -> InlineKeyboardMarkup:
    """
    Ban/unban confirmation keyboard.
    
    Args:
        telegram_id: Telegram user ID
        is_banned: Current status (True = banned)
    """
    builder = InlineKeyboardBuilder()
    if is_banned:
        b = em_btn('check', 'Да, разблокировать')
    else:
        b = em_btn('banned', 'Да, заблокировать')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_user_ban_confirm:{telegram_id}'))
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_user_view:{telegram_id}'))
    return builder.as_markup()

def key_view_kb(key_id: int, user_telegram_id: int) -> InlineKeyboardMarkup:
    """
    VPN key management keyboard.
    
    Args:
        key_id: Key ID
        user_telegram_id: Telegram owner ID (for return)
    """
    builder = InlineKeyboardBuilder()
    b = em_btn('calendar', 'Продлить')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_key_extend:{key_id}'))
    b = em_btn('refresh', 'Сбросить трафик')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_key_reset_traffic:{key_id}'))
    b = em_btn('paste', 'Изменить тарифный план')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_key_change_plan:{key_id}'))
    b = em_btn('trash', 'Удалить ключ')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_key_delete_ask:{key_id}'))
    builder.row(back_button(f'admin_user_view:{user_telegram_id}'), home_button())
    return builder.as_markup()


def key_plan_select_kb(
    key_id: int,
    tariffs: List[Dict[str, Any]],
    custom_tariff_id: int,
) -> InlineKeyboardMarkup:
    """Tariff choices for a full administrator key reissue."""
    builder = InlineKeyboardBuilder()
    for tariff in tariffs:
        hidden_suffix = ' · скрытый' if not tariff.get('is_active') else ''
        b = em_btn('paste', f"{tariff['name']}{hidden_suffix}")
        builder.row(InlineKeyboardButton(
            text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
            callback_data=f"admin_key_plan_select:{key_id}:{tariff['id']}",
        ))
    b = em_btn('wrench', 'Произвольный тариф')
    builder.row(InlineKeyboardButton(
        text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
        callback_data=f'admin_key_plan_select:{key_id}:{custom_tariff_id}',
    ))
    builder.row(back_button(f'admin_key_view:{key_id}'), home_button())
    return builder.as_markup()


def key_plan_confirm_kb(key_id: int, tariff_id: int) -> InlineKeyboardMarkup:
    """Confirmation for a full key plan reissue."""
    builder = InlineKeyboardBuilder()
    b = em_btn('check', 'Полностью переоформить')
    builder.row(InlineKeyboardButton(
        text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
        callback_data=f'admin_key_plan_apply:{key_id}:{tariff_id}',
    ))
    builder.row(back_button(f'admin_key_change_plan:{key_id}'), home_button())
    return builder.as_markup()


def key_plan_custom_confirm_kb(key_id: int) -> InlineKeyboardMarkup:
    """Confirmation for an administrator-defined custom plan."""
    builder = InlineKeyboardBuilder()
    b = em_btn('check', 'Полностью переоформить')
    builder.row(InlineKeyboardButton(
        text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
        callback_data='admin_key_plan_custom_apply',
    ))
    builder.row(back_button(f'admin_key_change_plan:{key_id}'), home_button())
    return builder.as_markup()


def add_key_group_kb(groups: List[Dict[str, Any]]) -> InlineKeyboardMarkup:
    """Group selection for a custom administrator key."""
    builder = InlineKeyboardBuilder()
    for group in groups:
        b = em_btn('folder', group['name'])
        builder.row(InlineKeyboardButton(
            text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
            callback_data=f"admin_add_key_group:{group['id']}",
        ))
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(
        text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
        callback_data='admin_user_add_key_cancel',
    ))
    return builder.as_markup()

def add_key_server_kb(servers: List[Dict[str, Any]]) -> InlineKeyboardMarkup:
    """
    Server selection keyboard for a new key.
    
    Args:
        servers: List of active servers
    """
    builder = InlineKeyboardBuilder()
    for server in servers:
        b = em_btn('server', server['name'])
        builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f"admin_add_key_server:{server['id']}"))
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_user_add_key_cancel'))
    return builder.as_markup()

def add_key_step_kb(step: int) -> InlineKeyboardMarkup:
    """
    Keyboard for steps to add a key (traffic, days).
    
    Args:
        step: Current step
    """
    builder = InlineKeyboardBuilder()
    buttons = []
    if step > 1:
        buttons.append(back_button('admin_add_key_back'))
    b = em_btn('cancel', 'Отмена')
    buttons.append(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_user_add_key_cancel'))
    builder.row(*buttons)
    return builder.as_markup()

def add_key_confirm_kb() -> InlineKeyboardMarkup:
    """Keyboard confirmation for key creation."""
    builder = InlineKeyboardBuilder()
    b = em_btn('check', 'Создать ключ')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_add_key_confirm'))
    b = em_btn('cancel', 'Отмена')
    builder.row(back_button('admin_add_key_back'), InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_user_add_key_cancel'))
    return builder.as_markup()

def users_input_cancel_kb() -> InlineKeyboardMarkup:
    """Cancel keyboard."""
    builder = InlineKeyboardBuilder()
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_users'))
    return builder.as_markup()

def key_action_cancel_kb(key_id: int, user_telegram_id: int) -> InlineKeyboardMarkup:
    """Undo keypad with key."""
    builder = InlineKeyboardBuilder()
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_key_view:{key_id}'))
    return builder.as_markup()

def key_delete_confirm_kb(key_id: int, user_telegram_id: int) -> InlineKeyboardMarkup:
    """Keypad to confirm key deletion."""
    builder = InlineKeyboardBuilder()
    b = em_btn('trash', 'Да, удалить')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_key_delete_confirm:{key_id}'))
    b = em_btn('cancel', 'Оставить')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_key_view:{key_id}'))
    return builder.as_markup()

def sync_deleted_menu_kb() -> InlineKeyboardMarkup:
    """Submenu for synchronizing remote keys."""
    builder = InlineKeyboardBuilder()
    b = em_btn('clean', 'Очистить панель')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_sync_deleted_panel_ask'))
    b = em_btn('trash', 'Очистить базу')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_sync_deleted_db_ask'))
    builder.row(back_button('admin_users'), home_button())
    return builder.as_markup()

def sync_deleted_panel_confirm_kb() -> InlineKeyboardMarkup:
    """Panel clear confirmation keypad."""
    builder = InlineKeyboardBuilder()
    b = em_btn('clean', 'Да, очистить панель')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_sync_deleted_panel_confirm'))
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_sync_deleted_menu'))
    return builder.as_markup()

def sync_deleted_db_confirm_kb() -> InlineKeyboardMarkup:
    """Keyboard confirmation to start scanning the database."""
    builder = InlineKeyboardBuilder()
    b = em_btn('scan', 'Начать сканирование')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_sync_deleted_db_confirm'))
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_sync_deleted_menu'))
    return builder.as_markup()

def sync_deleted_db_report_kb(report: Dict[str, Any]) -> InlineKeyboardMarkup:
    """Database scan report keyboard - a button for each category of problematic keys."""
    builder = InlineKeyboardBuilder()

    # Category 1: Serverless keys
    if report.get('null_total', 0) > 0:
        b = em_btn('trash', f"Без сервера ({report['null_total']})")
        builder.row(InlineKeyboardButton(
            text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
            callback_data='admin_sync_db_orphans_ask'
        ))

    # Category 2: remote servers
    for sid, count in report.get('deleted_srv_keys', {}).items():
        b = em_btn('ghost', f"Удалённый сервер ID {sid} ({count})")
        builder.row(InlineKeyboardButton(
            text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
            callback_data=f'admin_sync_db_gone_ask:{sid}'
        ))

    # Categories 3-5: by server
    for r in report.get('server_results', []):
        if r['status'] == 'reachable' and r.get('missing_count', 0) > 0:
            b = em_btn('trash', f"{r['name']}: нет на панели ({r['missing_count']})")
            builder.row(InlineKeyboardButton(
                text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
                callback_data=f'admin_sync_db_missing_ask:{r["server_id"]}'
            ))
        elif r['status'] == 'unreachable':
            active_mark = "" if r['is_active'] else f" {em_plain('pause')}"
            b = em_btn('warning', f"{r['name']}{active_mark}: недоступен ({r['total_keys']})")
            builder.row(InlineKeyboardButton(
                text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
                callback_data=f'admin_sync_db_unreach_ask:{r["server_id"]}'
            ))

    b = em_btn('refresh', 'Повторить')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_sync_deleted_db_confirm'))
    builder.row(back_button('admin_sync_deleted_menu'), home_button())
    return builder.as_markup()

def sync_db_orphans_confirm_kb() -> InlineKeyboardMarkup:
    """Keyboard confirmation for deleting keys without a server."""
    builder = InlineKeyboardBuilder()
    b = em_btn('trash', 'Да, удалить')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_sync_db_orphans_confirm'))
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_sync_deleted_menu'))
    return builder.as_markup()

def sync_db_gone_confirm_kb(server_id: int) -> InlineKeyboardMarkup:
    """Keyboard for confirming the deletion of remote server keys."""
    builder = InlineKeyboardBuilder()
    b = em_btn('trash', 'Да, удалить')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_sync_db_gone_confirm:{server_id}'))
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_sync_deleted_menu'))
    return builder.as_markup()

def sync_db_missing_confirm_kb(server_id: int) -> InlineKeyboardMarkup:
    """Keyboard to confirm deletion of keys missing from the panel."""
    builder = InlineKeyboardBuilder()
    b = em_btn('trash', 'Да, удалить')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_sync_db_missing_confirm:{server_id}'))
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_sync_deleted_menu'))
    return builder.as_markup()

def sync_db_unreach_confirm_kb(server_id: int) -> InlineKeyboardMarkup:
    """Confirmation keyboard for deleting unavailable server keys."""
    builder = InlineKeyboardBuilder()
    b = em_btn('alert', 'ДА, УДАЛИТЬ КЛЮЧИ')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f'admin_sync_db_unreach_confirm:{server_id}'))
    b = em_btn('cancel', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_sync_deleted_menu'))
    return builder.as_markup()
