from rest_framework import serializers
from .models import Student, Teacher

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'  # This will include all fields: id, name, roll, age
        # OR you can specify specific fields:
        # fields = ['id', 'name', 'roll', 'age']
        
    # Optional: Custom validation example
    def validate_roll(self, value):
        if value <= 0:
            raise serializers.ValidationError("Roll number must be positive")
        return value
    
    def validate_age(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError("Age must be between 0 and 100")
        return value

class TeacherSerializer(serializers.ModelSerializer):
    # You can add custom field representations if needed
    image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Teacher
        fields = ['id', 'name', 'designation', 'bio', 'image', 'image_url']
        # Or use '__all__' to include all fields
        # fields = '__all__'
    
    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
        return None
    
    # Optional: Custom validation for image
    def validate_image(self, value):
        if value:
            # Check file size (example: max 5MB)
            if value.size > 5 * 1024 * 1024:
                raise serializers.ValidationError("Image size cannot exceed 5MB")
            
            # Check file extension
            valid_extensions = ['.jpg', '.jpeg', '.png', '.gif']
            import os
            ext = os.path.splitext(value.name)[1].lower()
            if ext not in valid_extensions:
                raise serializers.ValidationError(f"Only {', '.join(valid_extensions)} files are allowed")
        return value