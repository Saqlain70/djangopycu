from rest_framework import serializers


class TaskSerializer(serializers.Serializer):
    title = serializers.CharField(min_length=3, max_length=120)
    description = serializers.CharField(
        max_length=1000, required=False, allow_blank=True, default=""
    )
    completed = serializers.BooleanField(required=False, default=False)


class TaskUpdateSerializer(serializers.Serializer):
    title = serializers.CharField(min_length=3, max_length=120, required=False)
    description = serializers.CharField(
        max_length=1000, required=False, allow_blank=True
    )
    completed = serializers.BooleanField(required=False)

    def validate(self, data):
        if not data:
            raise serializers.ValidationError(
                "At least one field is required for update."
            )
        return data
