from rest_framework.routers import DefaultRouter
from .views import StudentViewSet
from django.urls import path
from . import views

router = DefaultRouter()
router.register(r'students', StudentViewSet)

urlpatterns = router.urls + [

    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

]