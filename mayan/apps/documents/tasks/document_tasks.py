import logging
from datetime import timedelta
from pathlib import Path

from celery import group
from django.apps import apps
from django.contrib.auth import get_user_model
from django.db import OperationalError
from django.utils import timezone

from mayan.celery import app

from .document_file_tasks import task_document_file_create
from mayan.apps.documents.settings import (
    setting_auto_archival_cabinet_label,
    setting_auto_archival_period,
)
from .utils import execute_callback

logger = logging.getLogger(name=__name__)


@app.task(bind=True, ignore_result=True, retry_backoff=True)
def task_document_move_to_trash(self, document_id, user_id=None):
    Document = apps.get_model(app_label='documents', model_name='Document')
    User = get_user_model()

    try:
        if user_id:
            user = User.objects.get(pk=user_id)
        else:
            user = None
    except OperationalError as exception:
        raise self.retry(exc=exception)

    logger.debug(msg='Executing')
    try:
        document = Document.objects.get(pk=document_id)
        document._event_actor = user
        document.delete()
    except OperationalError as exception:
        raise self.retry(exc=exception)

    logger.debug(msg='Finished')


@app.task(bind=True, ignore_results=True, retry_backoff=True)
def task_document_upload(
    self,
    document_type_id,
    shared_uploaded_file_id,
    callback_dict=None,
    description=None,
    label=None,
    language=None,
    user_id=None,
):
    callback_dict = callback_dict or {}

    DocumentType = apps.get_model(app_label='documents', model_name='DocumentType')
    SharedUploadedFile = apps.get_model(
        app_label='storage', model_name='SharedUploadedFile'
    )
    User = get_user_model()

    try:
        document_type = DocumentType.objects.get(pk=document_type_id)
        shared_uploaded_file = SharedUploadedFile.objects.get(
            pk=shared_uploaded_file_id
        )
        if user_id:
            user = User.objects.get(pk=user_id)
        else:
            user = None
    except OperationalError as exception:
        raise self.retry(exc=exception)

    description = description or ''

    label = label or Path(str(shared_uploaded_file)).name

    try:
        document = document_type.documents_create(
            description=description, label=label, language=language, user=user
        )
    except OperationalError as exception:
        logger.error(
            'Operational error creating new document of type: %s, '
            'label: %s; %s. Retrying.',
            document_type,
            label,
            exception,
        )
        raise self.retry(exc=exception)
    except Exception as exception:
        logger.critical(
            'Unexpected exception while creating new document of type: %s, '
            'label: %s; %s',
            document_type,
            label,
            exception,
        )
        raise
    else:
        execute_callback(
            callback_dict=callback_dict, document=document, name='post_document_create'
        )

        task_document_file_create.apply_async(
            kwargs={
                'callback_dict': callback_dict,
                'document_id': document.pk,
                'filename': label,
                'is_document_upload_sequence': True,
                'shared_uploaded_file_id': shared_uploaded_file_id,
                'user_id': user_id,
            }
        )


@app.task(bind=True, ignore_results=True, retry_backoff=True)
def task_document_move_to_archive(self, document_id, archives_cabinet_id, user_id=None):
    User = get_user_model()
    Cabinet = apps.get_model(app_label='cabinets', model_name='Cabinet')
    Document = apps.get_model(app_label='documents', model_name='Document')

    try:
        user = User.objects.get(pk=user_id) if user_id else None
    except OperationalError as exception:
        raise self.retry(exc=exception)

    logger.debug(msg='Executing')
    try:
        document = Document.objects.get(pk=document_id)
        archives = Cabinet.objects.get(pk=archives_cabinet_id)

        for cabinet in document.cabinets.all():
            cabinet._document_remove(document, user=user)

        archives._document_add(document, user=user)
    except OperationalError as exception:
        raise self.retry(exc=exception)

    logger.debug(msg='Finished')


@app.task(bind=True, ignore_results=True, retry_backoff=True)
def task_document_auto_archive_periodic_check(self, user_id=None):
    Cabinet = apps.get_model(app_label='cabinets', model_name='Cabinet')
    Document = apps.get_model(app_label='documents', model_name='Document')

    logger.debug(msg='Executing')
    try:
        label = setting_auto_archival_cabinet_label.value

        ttl_seconds = setting_auto_archival_period.value
        threshold = timezone.now() - timedelta(seconds=ttl_seconds)

        archive, _ = Cabinet.objects.get_or_create(parent=None, label=label)
        documents = Document.valid.filter(datetime_created__lt=threshold).all()

        job = group(
            task_document_move_to_archive.s(document.pk, archive.pk, user_id=user_id)
            for document in documents
        )

        job.apply_async()
    except OperationalError as exception:
        raise self.retry(exc=exception)

    logger.debug(msg='Finished')
