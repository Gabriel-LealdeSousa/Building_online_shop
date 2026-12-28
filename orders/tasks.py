from celery import shared_task
from django.core.mail import send_mail
from .models import Order

@shared_task
def order_created(order_id):
    """
    Tarefa de notificação de email e
    pedido criada com sucesso!
    """
    order = Order.objects.get(id=order_id)
    subject = f'Pedido nr. {order.id}'
    message = (
        f'Olá {order.first_name}, \n\n'
        f'Você realizou o pedido com sucesso.'
        f'O ID do seu pedido é {order_id}.'
    )
    mail_sent = send_mail(
        subject, message, 'admin@myshop.com', [order.email]
    )
    return mail_sent