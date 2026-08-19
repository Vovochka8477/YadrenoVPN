"""Keyboards of the Yadreno Admin section."""
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from bot.utils.premium_emoji import em_btn
from bot.utils.telegram_links import build_telegram_link

from .admin_misc import back_button, home_button


def yadreno_admin_no_key_kb() -> InlineKeyboardMarkup:
    """Screen keyboard where api_key has not yet been set."""
    builder = InlineKeyboardBuilder()
    b = em_btn('token', 'Указать api_key')
    builder.row(
        InlineKeyboardButton(
            text=b['text'],
            icon_custom_emoji_id=b['icon_custom_emoji_id'],
            callback_data='admin_yadreno_set_key',
            style='primary',
        )
    )
    b = em_btn('admin_bot', 'Открыть @YadrenoAdmin_Bot')
    builder.row(
        InlineKeyboardButton(
            text=b['text'],
            icon_custom_emoji_id=b['icon_custom_emoji_id'],
            url=build_telegram_link('YadrenoAdmin_Bot'),
        )
    )
    builder.row(back_button('admin_panel'), home_button())
    return builder.as_markup()


def yadreno_admin_chat_kb(
    topic_id: int = 0,
    *,
    show_api_key_action: bool = True,
) -> InlineKeyboardMarkup:
    """Agent chat input keyboard."""
    builder = InlineKeyboardBuilder()
    b = em_btn('plus', 'Новый чат')
    primary_buttons = [
        InlineKeyboardButton(
            text=b['text'],
            icon_custom_emoji_id=b['icon_custom_emoji_id'],
            callback_data=f'admin_yadreno_new_chat:{int(topic_id)}',
        )
    ]
    if show_api_key_action:
        b2 = em_btn('token', 'Заменить api_key')
        primary_buttons.append(
            InlineKeyboardButton(
                text=b2['text'],
                icon_custom_emoji_id=b2['icon_custom_emoji_id'],
                callback_data='admin_yadreno_set_key',
            )
        )
    builder.row(*primary_buttons)
    builder.row(back_button('admin_panel'), home_button())
    return builder.as_markup()


def yadreno_admin_agent_kb(
    topic_id: int = 0,
    *,
    active_request: bool = True,
    viewer_url: str | None = None,
) -> InlineKeyboardMarkup:
    """Build controls for an active request or a completed agent response."""
    builder = InlineKeyboardBuilder()
    if viewer_url:
        b = em_btn('log', 'Открыть ответ')
        builder.row(
            InlineKeyboardButton(
                text=b['text'],
                icon_custom_emoji_id=b['icon_custom_emoji_id'],
                url=viewer_url,
            )
        )

    if active_request:
        b1 = em_btn('cancel', 'Отмена')
        primary_button = InlineKeyboardButton(
            text=b1['text'],
            icon_custom_emoji_id=b1['icon_custom_emoji_id'],
            callback_data=f'admin_yadreno_cancel:{int(topic_id)}',
        )
    else:
        b1 = em_btn('exit', 'Выйти')
        primary_button = InlineKeyboardButton(
            text=b1['text'],
            icon_custom_emoji_id=b1['icon_custom_emoji_id'],
            callback_data='admin_panel',
        )
    b2 = em_btn('refresh', 'Ну чё там?')
    builder.row(
        primary_button,
        InlineKeyboardButton(
            text=b2['text'],
            icon_custom_emoji_id=b2['icon_custom_emoji_id'],
            callback_data=f'admin_yadreno_nudge:{int(topic_id)}',
        ),
    )
    return builder.as_markup()


def yadreno_admin_request_error_kb(
    topic_id: int = 0,
    *,
    active_request: bool,
    configuration_error: bool = False,
    show_api_key_action: bool = True,
) -> InlineKeyboardMarkup:
    """Show task controls only when the rejected turn has an active request."""
    if configuration_error:
        return yadreno_admin_chat_kb(topic_id)
    if active_request:
        return yadreno_admin_agent_kb(topic_id)
    return yadreno_admin_chat_kb(
        topic_id,
        show_api_key_action=show_api_key_action,
    )


def yadreno_admin_cancel_key_kb() -> InlineKeyboardMarkup:
    """Keyboard to cancel input api_key."""
    builder = InlineKeyboardBuilder()
    b = em_btn('cancel', 'Отмена')
    builder.row(
        InlineKeyboardButton(
            text=b['text'],
            icon_custom_emoji_id=b['icon_custom_emoji_id'],
            callback_data='admin_yadreno',
        )
    )
    return builder.as_markup()
