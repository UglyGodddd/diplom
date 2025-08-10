from rest_framework import serializers
from .models import Post, Like, Comment, PostImage
from django.contrib.auth import get_user_model

User = get_user_model()


class PostImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostImage
        fields = ['id', 'image', 'post']


class CommentSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'user', 'post', 'text', 'created_at']
        extra_kwargs = {
            'post': {'write_only': True}
        }


class PostSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only=True)
    likes_count = serializers.IntegerField(source='likes.count', read_only=True)
    images = PostImageSerializer(many=True, read_only=True)
    comments = CommentSerializer(many=True, read_only=True)
    text = serializers.CharField()
    image = serializers.ImageField(required=False)

    class Meta:
        model = Post
        fields = ['id', 'author', 'text', 'created_at', 'likes_count', 'images', 'comments', 'image']


class LikeSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Like
        fields = ['id', 'user', 'post', 'created_at']
        extra_kwargs = {
            'post': {'write_only': True}
        }
