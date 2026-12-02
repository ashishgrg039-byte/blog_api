from rest_framework import serializers
from .models import Author, BlogPost, Category, Tag


class BlogPostSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username')

    class Meta:
        model = BlogPost
        fields = "__all__"

class AuthorSerializer(serializers.ModelSerializer):
    class Meta: 
        model =  Author
        fields = "__all__"

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model =  Category
        fields = "__all__"

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model =  Tag
        fields = "__all__"
