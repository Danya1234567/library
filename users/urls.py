from django.urls import path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from users.views import EmployeeViewSet, UserViewSet, RegisterViewSet

router = DefaultRouter()
router.register('employees', EmployeeViewSet)
router.register('users', UserViewSet)
router.register('register', RegisterViewSet,basename='register')

urlpatterns = [
    path('login/', TokenObtainPairView.as_view()),
    path('token/refresh/', TokenRefreshView.as_view()),
]
urlpatterns += router.urls