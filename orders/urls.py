from django.urls import path
from . import views


urlpatterns = [
   
    path('',views.OrderCreateListView.as_view(), name= "Orders" ),
    path('<int:order_id>/',views.OrderDetailView.as_view(), name= "Oders_Details " ),
    path('update_status/<int:order_id>/',views.UpdatdOrderStatus.as_view(), name= "Update_Orders  " ),
    path('user/<int:user_id>/orders/',views.UserOrdersView.as_view(), name= "users_orders " ),
    path('user/<int:user_id>/order/<int:order_id>/',views.UserOrdersDetail.as_view(), name= "specific user detail" ),
   
]

