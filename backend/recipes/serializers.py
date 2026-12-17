import json
from rest_framework import serializers

from .models import Tag, Ingredient, Recipe, IngredientInRecipe


class TagSerializer(serializers.ModelSerializer):

    class Meta:
        model = Tag
        fields = (
            'id',
            'name',
            'color',
            'slug'
        )


class IngredientSerializer(serializers.ModelSerializer):

    class Meta:
        model = Ingredient
        fields = (
            'id',
            'name',
            'measurement_unit'
        )


class IngredientInRecipeListSerializer(serializers.ListSerializer):
    def get_value(self, dictionary):
        raw = None
        if hasattr(dictionary, 'get'):
            raw = dictionary.get('ingredients')
        if isinstance(raw, str):
            try:
                return json.loads(raw)
            except (ValueError, TypeError):
                pass
        return super().get_value(dictionary)


class IngredientInRecipeSerializer(serializers.ModelSerializer):
    ingredient = serializers.PrimaryKeyRelatedField(
        queryset=Ingredient.objects.all()
    )

    class Meta:
        model = IngredientInRecipe
        fields = ('ingredient', 'amount')
        list_serializer_class = IngredientInRecipeListSerializer


class RecipeSerializer(serializers.ModelSerializer):
    tags = TagSerializer(many=True, read_only=True)
    ingredients = serializers.SerializerMethodField()
    is_favorited = serializers.SerializerMethodField()
    is_in_shopping_cart = serializers.SerializerMethodField()

    class Meta:
        model = Recipe
        fields = (
            'id',
            'author',
            'name',
            'text',
            'image',
            'created_at',
            'tags',
            'ingredients',
            'cooking_time',
            'is_favorited',
            'is_in_shopping_cart'
        )

    def get_is_favorited(self, obj):
        user = self.context['request'].user
        if user.is_authenticated:
            return obj.favorited_by.filter(user=user).exists()
        return False

    def get_is_in_shopping_cart(self, obj):
        user = self.context['request'].user
        if user.is_authenticated:
            return obj.in_shopping_cart.filter(user=user).exists()
        return False

    def get_ingredients(self, obj):
        return [
            {
                'ingredient': {
                    'id': item.ingredient.id,
                    'name': item.ingredient.name,
                    'measurement_unit': item.ingredient.measurement_unit,
                },
                'amount': item.amount,
            }
            for item in obj.ingredient_items.all()
        ]


class RecipeCreateSerializer(serializers.ModelSerializer):
    tags = serializers.SlugRelatedField(
        many=True,
        queryset=Tag.objects.all(),
        slug_field='slug',
        required=False
    )
    ingredients = IngredientInRecipeSerializer(many=True)

    class Meta:
        model = Recipe
        fields = (
            'name',
            'text',
            'image',
            'tags',
            'ingredients',
            'cooking_time'
        )

    def create(self, validated_data):
        items = validated_data.pop('ingredients', [])
        tags = validated_data.pop('tags', [])
        recipe = Recipe.objects.create(**validated_data)
        recipe.tags.set(tags)

        for item in items:
            IngredientInRecipe.objects.create(
                recipe=recipe,
                ingredient=item['ingredient'],
                amount=item['amount'],
            )
        return recipe

    def update(self, instance, validated_data):
        items = validated_data.pop('ingredients', None)
        tags = validated_data.pop('tags', None)

        instance = super().update(instance, validated_data)

        if tags is not None:
            instance.tags.set(tags)
        if items is not None:
            instance.ingredient_items.all().delete()
            IngredientInRecipe.objects.bulk_create([
                IngredientInRecipe(
                    recipe=instance,
                    ingredient=item['ingredient'],
                    amount=item['amount'],
                )
                for item in items
            ])
        return instance

    def to_representation(self, instance):
        return RecipeSerializer(
            instance,
            context=self.context
        ).to_representation(instance)
