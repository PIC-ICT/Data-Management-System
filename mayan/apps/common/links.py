from django.utils.translation import gettext_lazy as _

from mayan.apps.navigation.links import Link, Separator
from mayan.apps.navigation.utils import get_content_type_kwargs_factory

from .icons import (
    icon_about, icon_book, icon_documentation, icon_forum,
    icon_knowledge_base, icon_license, icon_mailing_list, icon_object_copy,
    icon_release_notes, icon_setup, icon_source_code, icon_store,
    icon_support, icon_tools
)
from .literals import (
    URL_BOOK, URL_DOCUMENTATION, URL_FORUM, URL_KNOWLEDGE_BASE,
    URL_MAILING_LIST, URL_RELEASE_NOTES, URL_SOURCE_CODE, URL_STORE,
    URL_SUPPORT
)
from .permissions import permission_object_copy


def link_condition_false(context, resolved_object):
    '''
    This function is used to hide a link.
    '''
    return False


def object_copy_conditional_disable(context, resolved_object):
    # Hidden import.
    from .classes import ModelCopy

    if not resolved_object:
        return False
    else:
        try:
            return ModelCopy.get(
                model=resolved_object._meta.model
            ).test_condition(instance=resolved_object)
        except KeyError:
            return False


link_about = Link(
    icon=icon_about, text=_(message='About this'), view='common:about_view',
    condition=link_condition_false
)
link_book = Link(
    icon=icon_book, tags='new_window', text=_(message='Get the book'),
    url=URL_BOOK, condition=link_condition_false
)
link_documentation = Link(
    icon=icon_documentation, tags='new_window',
    text=_(message='Documentation'), url=URL_DOCUMENTATION,
    condition=link_condition_false
)
link_forum = Link(
    icon=icon_forum, tags='new_window', text=_(message='Forum'),
    url=URL_FORUM, condition=link_condition_false
)
link_knowledge_base = Link(
    icon=icon_knowledge_base, tags='new_window',
    text=_(message='Knowledge base'), url=URL_KNOWLEDGE_BASE,
    condition=link_condition_false
)
link_license = Link(
    icon=icon_license, text=_(message='License'), view='common:license_view',
    condition=link_condition_false
)
link_mailing_list = Link(
    icon=icon_mailing_list, text=_(message='Mailing list'),
    url=URL_MAILING_LIST, condition=link_condition_false
)
link_object_copy = Link(
    condition=object_copy_conditional_disable,
    icon=icon_object_copy, kwargs=get_content_type_kwargs_factory(),
    text=_(message='Copy'), permission=permission_object_copy,
    view='common:object_copy'
)
link_release_notes = Link(
    icon=icon_release_notes, tags='new_window',
    text=_(message='Release notes'), url=URL_RELEASE_NOTES,
    condition=link_condition_false
)
link_separator_information = Separator()
link_setup = Link(
    icon=icon_setup, text=_(message='Setup'), view='common:setup_list'
)
link_source_code = Link(
    icon=icon_source_code, tags='new_window', text=_(message='Source code'),
    url=URL_SOURCE_CODE, condition=link_condition_false
)
link_store = Link(
    icon=icon_store, tags='new_window', text=_(message='Online store'),
    url=URL_STORE, condition=link_condition_false
)
link_support = Link(
    icon=icon_support, tags='new_window', text=_(message='Support'),
    url=URL_SUPPORT, condition=link_condition_false
)
link_tools = Link(
    icon=icon_tools, text=_(message='Tools'), view='common:tools_list'
)
