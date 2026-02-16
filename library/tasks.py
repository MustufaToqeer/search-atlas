from celery import shared_task
from .models import Loan
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone


@shared_task
def send_loan_notification(loan_id):
    try:
        loan = Loan.objects.get(id=loan_id)
        member_email = loan.member.user.email
        book_title = loan.book.title
        send_mail(
            subject="Book Loaned Successfully",
            message=f'Hello {loan.member.user.username},\n\nYou have successfully loaned "{book_title}".\nPlease return it by the due date.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[member_email],
            fail_silently=False,
        )
    except Loan.DoesNotExist:
        pass


@shared_task
def check_overdue_loans():
    current_date = timezone.now().date()
    # Filter out loans where books are not returned past the due date and reminder is not sent
    filtered_loans = Loan.objects.filter(is_returned=False, due_date__gte=current_date, is_reminder_sent=False)
    if filtered_loans:
        for loan in filtered_loans:
            send_mail(
                subject="Reminder - Please return the book",
                message=f"The due date is passed for you to return the book. Please return it on time to avoid penalty",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[loan.member.user.email],
                fail_silently=False,
            )
            loan.is_reminder_sent = True
            loan.save()
        return {"status": "Successfully sent the reminder"}
    return {"status": "No loans to be send reminder to."}
