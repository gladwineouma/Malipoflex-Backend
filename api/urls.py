from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .views import (
    LoanAccountViewSet,
    GuarantorViewSet,
    LoanRepaymentViewSet,
    TransactionViewSet,
    PensionViewSet,
    PolicyViewSet,
    PensionAccountViewSet,
    UserViewSet,
    RegisterView,
    LoginView,
    ProfileView,
    ForgotPasswordView,
    VerifyOTPView,
    ResetPasswordView,
)

router = DefaultRouter()
router.register(r'loan-accounts', LoanAccountViewSet)
router.register(r'guarantors', GuarantorViewSet)
router.register(r'loan-repayments', LoanRepaymentViewSet)
router.register(r'users', UserViewSet, basename='user')
router.register(r'pensions', PensionViewSet)
router.register(r'policies', PolicyViewSet)
router.register(r'transactions', TransactionViewSet, basename='transaction')
router.register(r'savings-accounts', views.SavingsAccountViewSet, basename='savingsaccount')
router.register(r'savings-contributions', views.SavingsContributionViewSet, basename='savingscontribution')
router.register(r'vsla-accounts', views.VSLAAccountViewSet, basename='vslaaccount')
router.register(r'pension-accounts', PensionAccountViewSet, basename='pensionaccount')

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('forgot-password/', ForgotPasswordView.as_view(), name='forgot-password'),
    path('verify-code/', VerifyOTPView.as_view(), name='verify-code'),
    path('reset-password/', ResetPasswordView.as_view(), name='reset-password'),
    path('expire-guarantors/', views.expire_guarantors_manual, name='expire_guarantors'),
]