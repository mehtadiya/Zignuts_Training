from django.utils import timezone
from rest_framework import serializers

from .models import Task


class TaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task
        fields = [
            'id', 'title', 'description', 'due_date',
            'priority', 'status', 'created_at',
        ]
        read_only_fields = ['id', 'created_at']

    def validate_title(self, value):
        if len(value) < 3:
            raise serializers.ValidationError(
                'Title must be at least 3 characters.'
            )
        return value

    def validate_due_date(self, value):
        date_changed = self.instance is None or self.instance.due_date != value
        if date_changed and value < timezone.localdate():
            raise serializers.ValidationError(
                'Due date cannot be in the past.'
            )
        return value