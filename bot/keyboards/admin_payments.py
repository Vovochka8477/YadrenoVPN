from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from typing import List, Dict, Any, Optional

from .admin_misc import back_button, home_button, cancel_button, state_pair_buttons
from bot.utils.premium_emoji import em_btn


def _status_dot(enabled: bool) -> str:
    return '🟢' if enabled else '⚪'

def payments_menu_kb(stars_enabled: bool, crypto_enabled: bool, cards_enabled: bool, qr_enabled: bool=False, demo_enabled: bool=False, wata_enabled: bool=False, platega_enabled: bool=False, cardlink_enabled: bool=False, notify_enabled: bool=False, cryptobot_enabled: bool=False, transfer_enabled: bool=False) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    stars_status = _status_dot(stars_enabled)
    cryptobot_status = _status_dot(cryptobot_enabled)
    builder.row(
        InlineKeyboardButton(text=f'{stars_status} Telegram Stars', callback_data='admin_payments_toggle_stars'),
        InlineKeyboardButton(text=f'{cryptobot_status} Crypto Pay', callback_data='admin_payments_cryptobot'),
    )
    if crypto_enabled:
        b = em_btn('coin', 'Ya.Seller')
        builder.row(InlineKeyboardButton(
            text=f'🟢 Ya.Seller',
            callback_data='admin_payments_toggle_crypto',
        ))
    cards_status = _status_dot(cards_enabled)
    qr_status = _status_dot(qr_enabled)
    builder.row(
        InlineKeyboardButton(text=f'{cards_status} TG payments', callback_data='admin_payments_cards'),
        InlineKeyboardButton(text=f'{qr_status} ЮКасса', callback_data='admin_payments_qr'),
    )
    wata_status = _status_dot(wata_enabled)
    platega_status = _status_dot(platega_enabled)
    builder.row(
        InlineKeyboardButton(text=f'{wata_status} WATA', callback_data='admin_payments_wata'),
        InlineKeyboardButton(text=f'{platega_status} Platega', callback_data='admin_payments_platega'),
    )
    cardlink_status = _status_dot(cardlink_enabled)
    demo_status = _status_dot(demo_enabled)
    transfer_status = _status_dot(transfer_enabled)
    builder.row(
        InlineKeyboardButton(text=f'{cardlink_status} Cardlink', callback_data='admin_payments_cardlink'),
        InlineKeyboardButton(text=f'{demo_status} Демо оплата (РФ)', callback_data='admin_payments_toggle_demo'),
    )
    builder.row(
        InlineKeyboardButton(text=f'{transfer_status} Переводом', callback_data='admin_payments_transfer'),
    )
    notify_status = _status_dot(notify_enabled)
    builder.row(InlineKeyboardButton(text=f'{notify_status} Сообщать об оплатах', callback_data='admin_toggle_payment_notify'))
    b = em_btn('folder', 'Группы тарифов')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_groups'))
    b = em_btn('paste', 'Тарифы')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_tariffs'))
    b = em_btn('money', 'Валюта и курсы')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_payment_rates'))
    b = em_btn('gift', 'Пробная подписка')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_trial'))
    builder.row(back_button('admin_panel'), home_button())
    return builder.as_markup()


def payment_rates_kb(base_currency: str = 'RUB') -> InlineKeyboardMarkup:
    base = str(base_currency or 'RUB').upper()
    builder = InlineKeyboardBuilder()
    b = em_btn('coin', 'Изменить курс USDT')
    builder.row(InlineKeyboardButton(
        text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
        callback_data='admin_payment_rate_edit:USDT',
    ))
    b = em_btn('star_currency', 'Изменить курс Stars')
    builder.row(InlineKeyboardButton(
        text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
        callback_data='admin_payment_rate_edit:XTR',
    ))
    if base == 'USD':
        b = em_btn('money', 'Изменить курс RUB')
        builder.row(InlineKeyboardButton(
            text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
            callback_data='admin_payment_rate_edit:RUB',
        ))
    else:
        b = em_btn('dollar', 'Изменить курс USD')
        builder.row(InlineKeyboardButton(
            text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
            callback_data='admin_payment_rate_edit:USD',
        ))
    target = 'USD' if base == 'RUB' else 'RUB'
    b = em_btn('dollar', f'Сменить базовую валюту на {target}')
    builder.row(InlineKeyboardButton(
        text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
        callback_data=f'admin_base_currency_select:{target}',
    ))
    builder.row(back_button('admin_payments'), home_button())
    return builder.as_markup()


def base_currency_switch_input_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(back_button('admin_payment_rates'), home_button())
    return builder.as_markup()


def base_currency_switch_confirm_kb(target_currency: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('check', f'Переключить на {str(target_currency).upper()}')
    builder.row(InlineKeyboardButton(
        text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
        callback_data='admin_base_currency_confirm',
    ))
    builder.row(back_button('admin_payment_rates'), home_button())
    return builder.as_markup()


def wata_management_kb(is_enabled: bool) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(*state_pair_buttons(
        is_enabled, 'Включено', 'admin_wata_mgmt_set:1',
        'Выключено', 'admin_wata_mgmt_set:0',
    ))
    b = em_btn('token', 'Изменить JWT-токен')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_wata_mgmt_edit_token'))
    builder.row(back_button('admin_payments'), home_button())
    return builder.as_markup()


def platega_management_kb(is_enabled: bool) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(*state_pair_buttons(
        is_enabled, 'Включено', 'admin_platega_mgmt_set:1',
        'Выключено', 'admin_platega_mgmt_set:0',
    ))
    b = em_btn('id', 'Изменить Merchant ID')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_platega_mgmt_edit_merchant'))
    b = em_btn('secret', 'Изменить API-ключ')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_platega_mgmt_edit_secret'))
    builder.row(back_button('admin_payments'), home_button())
    return builder.as_markup()


def cardlink_management_kb(is_enabled: bool) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(*state_pair_buttons(
        is_enabled, 'Включено', 'admin_cardlink_mgmt_set:1',
        'Выключено', 'admin_cardlink_mgmt_set:0',
    ))
    b = em_btn('id', 'Изменить Shop ID')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_cardlink_mgmt_edit_shop_id'))
    b = em_btn('secret', 'Изменить API-токен')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_cardlink_mgmt_edit_api_token'))
    builder.row(back_button('admin_payments'), home_button())
    return builder.as_markup()


def cryptobot_management_kb(is_enabled: bool) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(*state_pair_buttons(
        is_enabled, 'Включено', 'admin_cryptobot_mgmt_set:1',
        'Выключено', 'admin_cryptobot_mgmt_set:0',
    ))
    b = em_btn('secret', 'Изменить API-токен')
    builder.row(InlineKeyboardButton(
        text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'],
        callback_data='admin_cryptobot_mgmt_edit_token',
    ))
    builder.row(back_button('admin_payments'), home_button())
    return builder.as_markup()

def crypto_setup_kb(step: int) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    buttons = []
    if step > 1:
        b = em_btn('prev', 'Назад')
        buttons.append(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_crypto_setup_back'))
    b = em_btn('cancel', 'Отмена')
    buttons.append(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_payments'))
    builder.row(*buttons)
    return builder.as_markup()

def crypto_setup_confirm_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    b = em_btn('check', 'Сохранить и включить')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_crypto_setup_save'))
    b1 = em_btn('prev', 'Назад')
    b2 = em_btn('cancel', 'Отмена')
    builder.row(
        InlineKeyboardButton(text=b1['text'], icon_custom_emoji_id=b1['icon_custom_emoji_id'], callback_data='admin_crypto_setup_back'),
        InlineKeyboardButton(text=b2['text'], icon_custom_emoji_id=b2['icon_custom_emoji_id'], callback_data='admin_payments'),
    )
    return builder.as_markup()

def cards_management_kb(is_enabled: bool) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(*state_pair_buttons(
        is_enabled, 'Включено', 'admin_cards_mgmt_set:1',
        'Выключено', 'admin_cards_mgmt_set:0',
    ))
    b = em_btn('link', 'Изменить Provider Token')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_cards_mgmt_edit_token'))
    builder.row(back_button('admin_payments'), home_button())
    return builder.as_markup()


def qr_management_kb(is_enabled: bool) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(*state_pair_buttons(
        is_enabled, 'Включено', 'admin_qr_mgmt_set:1',
        'Выключено', 'admin_qr_mgmt_set:0',
    ))
    b = em_btn('shop', 'Изменить Shop ID')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_qr_edit_shop_id'))
    b = em_btn('secret', 'Изменить Secret Key')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_qr_edit_secret'))
    builder.row(back_button('admin_payments'), home_button())
    return builder.as_markup()


def edit_crypto_kb(current_param: int, total_params: int) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    nav_buttons = []
    if current_param > 0:
        b = em_btn('prev', 'Пред.')
        nav_buttons.append(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_crypto_edit_prev'))
    else:
        nav_buttons.append(InlineKeyboardButton(text='—', callback_data='noop'))
    if current_param < total_params - 1:
        b = em_btn('next', 'След.')
        nav_buttons.append(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_crypto_edit_next'))
    else:
        nav_buttons.append(InlineKeyboardButton(text='—', callback_data='noop'))
    builder.row(*nav_buttons)
    b = em_btn('check', 'Готово')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_crypto_edit_done'))
    return builder.as_markup()

def crypto_management_kb(is_enabled: bool) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(*state_pair_buttons(
        is_enabled, 'Включено', 'admin_crypto_mgmt_set:1',
        'Выключено', 'admin_crypto_mgmt_set:0',
    ))
    b = em_btn('link', 'Изменить ссылку на товар')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_crypto_mgmt_edit_url'))
    b = em_btn('secret', 'Изменить секретный ключ')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_crypto_mgmt_edit_secret'))
    builder.row(back_button('admin_payments'), home_button())
    return builder.as_markup()


def transfer_management_kb(is_enabled: bool) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(*state_pair_buttons(
        is_enabled, 'Включено', 'admin_transfer_mgmt_set:1',
        'Выключено', 'admin_transfer_mgmt_set:0',
    ))
    b = em_btn('paste', 'Изменить реквизиты')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_transfer_mgmt_edit'))
    b = em_btn('users', 'Ожидающие заявки')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data='admin_transfer_pending'))
    builder.row(back_button('admin_payments'), home_button())
    return builder.as_markup()


def transfer_pending_kb(requests: list, page: int = 0, per_page: int = 5) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    start = page * per_page
    end = start + per_page
    for req in requests[start:end]:
        oid = req['order_id']
        uid = req.get('telegram_id', '?')
        amt = req.get('amount_cents', 0)
        label = f"👤 {uid} · 💰 {amt} · {oid[:12]}"
        builder.row(InlineKeyboardButton(text=label, callback_data=f'admin_transfer_view:{oid}'))
    total_pages = max(1, (len(requests) + per_page - 1) // per_page)
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text='◀️', callback_data=f'admin_transfer_page:{page - 1}'))
    nav.append(InlineKeyboardButton(text=f'{page + 1}/{total_pages}', callback_data='noop'))
    if page < total_pages - 1:
        nav.append(InlineKeyboardButton(text='▶️', callback_data=f'admin_transfer_page:{page + 1}'))
    if nav:
        builder.row(*nav)
    builder.row(back_button('admin_payments_transfer'), home_button())
    return builder.as_markup()


def transfer_view_kb(order_id: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text='✅ Подтвердить', callback_data=f'admin_transfer_confirm:{order_id}'),
        InlineKeyboardButton(text='❌ Отклонить', callback_data=f'admin_transfer_reject:{order_id}'),
    )
    builder.row(back_button('admin_transfer_pending', text='⬅️ К списку'))
    builder.row(home_button())
    return builder.as_markup()
