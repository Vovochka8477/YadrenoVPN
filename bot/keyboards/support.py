from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder
from bot.utils.premium_emoji import em_btn


def support_contact_kb(support_link: str) -> InlineKeyboardMarkup:
    """Keyboard transition to external support."""
    builder = InlineKeyboardBuilder()
    b = em_btn('chat', 'Написать в поддержку')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], url=support_link))
    b = em_btn('home', 'На главную')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data="start"))
    return builder.as_markup()


def user_support_reply_kb(thread_id: int) -> InlineKeyboardMarkup:
    """Fallback keyboard for a user reply in the support chain."""
    builder = InlineKeyboardBuilder()
    b = em_btn('chat', 'Ответить')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f"support_reply:{thread_id}"))
    b = em_btn('home', 'На главную')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data="start"))
    return builder.as_markup()


def admin_support_reply_kb(thread_id: int) -> InlineKeyboardMarkup:
    """Admin response button in the support chain."""
    builder = InlineKeyboardBuilder()
    b = em_btn('chat', 'Ответить')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=f"admin_support_reply:{thread_id}"))
    return builder.as_markup()


def support_user_cancel_kb() -> InlineKeyboardMarkup:
    """Keyboard override user input support."""
    builder = InlineKeyboardBuilder()
    b = em_btn('cross', 'Отмена')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data="start"))
    return builder.as_markup()


def support_admin_cancel_kb(back_callback: str = "admin_panel") -> InlineKeyboardMarkup:
    """Keyboard cancel admin input support."""
    builder = InlineKeyboardBuilder()
    b = em_btn('prev', 'Назад')
    builder.row(
        InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data=back_callback),
    )
    b = em_btn('home', 'На главную')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data="admin_panel"))
    return builder.as_markup()


def support_admin_home_kb() -> InlineKeyboardMarkup:
    """The admin keyboard returns to the main admin area."""
    builder = InlineKeyboardBuilder()
    b = em_btn('home', 'На главную')
    builder.row(InlineKeyboardButton(text=b['text'], icon_custom_emoji_id=b['icon_custom_emoji_id'], callback_data="admin_panel"))
    return builder.as_markup()
