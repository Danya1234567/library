from django.conf import settings
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.db import transaction
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode
from rest_framework.exceptions import APIException
from rest_framework.permissions import AllowAny
from rest_framework.viewsets import ModelViewSet

from library.pagination import Pagination
from users.models import Employee, User
from users.serializer.employee import EmployeeSerializer, EmployeeWriteSerializer
from users.serializer.register import RegisterSerializer
from users.serializer.user import UserSerializer, UserWriteSerializer


# Create your views here.


class EmployeeViewSet(ModelViewSet):
    queryset = Employee.objects.select_related('user','position','library').prefetch_related('shift')
    serializer_class = EmployeeSerializer
    pagination_class = Pagination

    def get_serializer_class(self):
        if self.action in ('update','partial_update','create'):
            return EmployeeWriteSerializer
        return super().get_serializer_class()

class UserViewSet(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    pagination_class = Pagination

    def get_serializer_class(self):
        if self.action in ('update','partial_update','create'):
            return UserWriteSerializer
        return super().get_serializer_class()

    def get_queryset(self):
        qs = super().get_queryset()
        user = self.request.user
        if user.is_staff:
            return qs
        return qs.filter(pk=user.pk)

class RegisterViewSet(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def perform_create(self, serializer):
        try:
            with transaction.atomic():
                user = serializer.save()
                uid = urlsafe_base64_encode(force_bytes(user.pk))
                token = default_token_generator.make_token(user)
                verification_url = f"{settings.FRONTEND_URL}/verify-email/{uid}/{token}/"
                send_mail(
                    subject='Подтверждение электронной почты',
                    message=(
                        f'Здравствуйте, {user.username}!\n\n'
                        f'Спасибо за регистрацию. >_<\n\n'
                        f'Для подтверждения вашей электронной почты '
                        f'перейдите по ссылке:\n\n'
                        f'{verification_url}\n\n'
                        f'Если вы не регистрировались на нашем сайте, '
                        f'просто проигнорируйте это письмо.'
                    ),
                    from_email=None,
                    recipient_list=[user.email],
                    fail_silently=False,
                )
        except Exception:
            raise EmailNotSent()

class EmailNotSent(APIException):
    status_code = 503
    default_detail = 'Could not send the confirmation email. Please try again later.'
    default_code = 'email_not_sent'