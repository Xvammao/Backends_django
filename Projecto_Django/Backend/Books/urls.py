from rest_framework.routers import DefaultRouter
from .libros import libros_views 

router = DefaultRouter()
router.register(r'libros', libros_views.BookViewset, basename= "lista_libros")

urlpatterns = router.urls



