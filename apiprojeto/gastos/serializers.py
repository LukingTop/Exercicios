from rest_framework import serializers
from .models import Gasto

class GastoSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = Gasto
        fields = ['id','owner','descricao','valor','data']