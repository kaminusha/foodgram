from django.core.management.base import BaseCommand
from recipes.models import Tag


class Command(BaseCommand):
    def handle(self, *args, **options):
        created = 0
        skipped = 0

        tags = [
            ('Десерт', 'desert', '#FFA500'),
            ('Завтрак', 'breakfast', '#FF0000'),
            ('Обед', 'lunch', '#008000'),
            ('Ужин', 'dinner', '#FFA500'),
        ]

        for name, slug, color in tags:
            _, created_flag = Tag.objects.get_or_create(
                name=name,
                slug=slug,
                color=color,
            )
            if created_flag:
                created += 1
            else:
                skipped += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Готово. Создано: {created}, уже были {skipped}'
            )
        )
