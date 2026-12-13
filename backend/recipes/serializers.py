from rest_framework import serializers

from .models import Tag, Ingredient, Recipe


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


# class RecipeSerializer(serializers.ModelSerializer):

#     class Meta:
#         model = Recipe
#         fields = (
#             'author',
#             'name',
#             'text',
#             'image',
#             'created_at',
#             'tags',
#             'ingredients'
#         )
