from django.forms import ValidationError
from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()
    

class RegistarSerializer(serializers.ModelSerializer):
    
    password = serializers.CharField(max_length=60, min_length=8,write_only=True, required=True)
    confirm_password = serializers.CharField(max_length=60, min_length=8,write_only=True, required=True)
    

    class Meta:
        model = User
        fields = ['first_name', 'last_name','email', 'password','confirm_password']
        read_only_fields = ['username']
        extra_kwargs = {
            'email': {'required': True},
        }
    def validate(self, data):
        if data['password'] != data['confirm_password']:
            raise ValidationError("Password and confirmation password do not match.")
            
        data.pop('confirm_password')
        return data
        
    def create(self , validated_data):
        if 'username' not in validated_data:
            validated_data['username'] = validated_data['email'].split('@')[0]
            
        user = User.objects.create_user(
                first_name = validated_data['first_name'],
                last_name = validated_data['last_name'],
                email = validated_data['email'],
                username = validated_data['username'],
                password = validated_data['password']
            )
        return user
    
class LoginSerializer(serializers.Serializer):
    
    password = serializers.CharField(max_length=60,write_only=True, required=True)
    email = serializers.EmailField(max_length=60,write_only=True, required=True)
    
class ChangePasswordSerializer(serializers.Serializer):
    
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True)


    def validate_old_password(self, value):
        user = self.context['request'].user
        if not user.check_password(value):
            raise serializers.ValidationError("كلمة المرور القديمة غير صحيحة.")
        return value


class ResetPasswordSerializer(serializers.Serializer):
    
    email = serializers.EmailField(required=True)
    
    new_password = serializers.CharField(required=True)
    
    
"""{
"email" : "loay@gmail.com",
"new_password" : "loay"
}"""
