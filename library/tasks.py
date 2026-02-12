import logging

from datetime import date

from celery import shared_task
from .models import Loan
from django.core.mail import send_mail
from django.conf import settings

logger = logging.getLogger(__name__)


@shared_task
def send_loan_notification(loan_id):
    try:
        loan = Loan.objects.get(id=loan_id)
        member_email = loan.member.user.email
        book_title = loan.book.title
        send_mail(
            subject='Book Loaned Successfully',
            message=f'Hello {loan.member.user.username},\n\nYou have successfully loaned "{book_title}".\nPlease return it by the due date.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[member_email],
            fail_silently=False,
        )
    except Loan.DoesNotExist:
        pass


@shared_task
def check_overdue_loans():
    today = date.today()

    all_due_loans = Loan.objects.select_related(
        'member',
        'member__user',
        'book'
    ).filter(is_returned=False, due_date__lt=today)

    for current_loan in all_due_loans:
        member_email = current_loan.member.user.email
        book_title = current_loan.book.title
        username = current_loan.member.user.username

        try:
            send_mail(
                subject='Load due date reminder',
                message=f'Hello {username},\n\nYou have book loaned "{book_title}".\nPlease return it by the due date.',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[member_email],
                fail_silently=False,
            )
        except Exception:
            logger.error(f"Failed to send email for id {current_loan.id}", exc_info=True)


