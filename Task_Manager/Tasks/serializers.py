from rest_framework import serializers


class TaskSerializer(serializers.Serializer):
    """Serializer for MongoDB Task documents via mongoengine"""
    id = serializers.SerializerMethodField()
    user_id = serializers.CharField(required=False, read_only=True)
    title = serializers.CharField(max_length=100)
    description = serializers.CharField()
    status = serializers.CharField(max_length=20, default="Pending")
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)

    def get_id(self, obj):
        return str(obj.id) if hasattr(obj, 'id') else None

    def validate_title(self, value):
        if not value or len(value.strip()) == 0:
            raise serializers.ValidationError("Title cannot be empty")
        return value

    def validate_description(self, value):
        if not value or len(value.strip()) == 0:
            raise serializers.ValidationError("Description cannot be empty")
        return value

    def validate_status(self, value):
        
        status_mapping = {
            "pending": "Pending",
            "in-progress": "In Progress",
            "completed": "Completed",
            "Pending": "Pending",
            "In Progress": "In Progress",
            "Completed": "Completed"
        }
        
        if value not in status_mapping:
            raise serializers.ValidationError(f"Status must be one of {list(status_mapping.keys())}")
        return status_mapping[value]
