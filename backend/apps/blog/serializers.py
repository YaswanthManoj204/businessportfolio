from rest_framework import serializers
from .models import Author, Category, Tag, BlogPost


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['id', 'name', 'role', 'bio', 'avatar', 'avatar_alt']


class CategorySerializer(serializers.ModelSerializer):
    post_count = serializers.IntegerField(read_only=True, default=0)

    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description', 'post_count']


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name', 'slug']


class BlogPostListSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = BlogPost
        fields = [
            'id',
            'title',
            'slug',
            'excerpt',
            'featured_image',
            'featured_image_alt',
            'author',
            'category',
            'tags',
            'is_featured',
            'published_at',
            'reading_time_minutes',
        ]


class BlogPostDetailSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)
    seo = serializers.SerializerMethodField()

    class Meta:
        model = BlogPost
        fields = [
            'id',
            'title',
            'slug',
            'excerpt',
            'content',
            'featured_image',
            'featured_image_alt',
            'author',
            'category',
            'tags',
            'status',
            'is_featured',
            'published_at',
            'updated_at',
            'reading_time_minutes',
            'seo',
        ]

    def get_seo(self, obj):
        request = self.context.get('request')
        og_img = obj.og_image or obj.featured_image
        og_img_url = request.build_absolute_uri(og_img.url) if (og_img and request) else (og_img.url if og_img else '')
        return {
            'seo_title': obj.seo_title or obj.title,
            'seo_description': obj.seo_description or obj.excerpt,
            'canonical_url': obj.canonical_url,
            'og_title': obj.og_title or obj.seo_title or obj.title,
            'og_description': obj.og_description or obj.seo_description or obj.excerpt,
            'og_image': og_img_url,
            'twitter_card_type': obj.twitter_card_type,
            'no_index': obj.no_index,
            'no_follow': obj.no_follow,
        }
