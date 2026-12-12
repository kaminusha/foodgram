from django.contrib import admin

from .models import (
    Tag, Ingredient, Recipe, IngredientInRecipe, Favorite, ShoppingCart
)


# Register your models here.
class IngredientInRecipeInline(admin.TabularInline):
    model = IngredientInRecipe
    extra = 1


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'color')
    search_fields = ('name',)


@admin.register(Ingredient)
class IngredientAdmin(admin.ModelAdmin):
    list_display = ('name', 'measurement_unit')
    search_fields = ('name',)


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ('name', 'author', 'cooking_time', 'favorites_count')
    search_fields = ('name', 'text')
    list_filter = ('tags',)
    inlines = (IngredientInRecipeInline,)

    @admin.display(description='В избранном')
    def favorites_count(self, obj):
        return obj.favorited_by.count()


@admin.register(IngredientInRecipe)
class IngredientInRecipeАdmin(admin.ModelAdmin):
    list_display = ('recipe', 'ingredient', 'amount')


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('user', 'recipe')


@admin.register(ShoppingCart)
class ShoppingCartAdmin(admin.ModelAdmin):
    list_display = ('user', 'recipe')
