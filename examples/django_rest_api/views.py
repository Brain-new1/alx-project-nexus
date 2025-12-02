from rest_framework.viewsets import ModelViewSet
from .models import Item
from .serializers import ItemSerializer

class ItemView(ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
