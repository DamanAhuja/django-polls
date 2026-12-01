from django.db import migrations

POLLS = [
    ("What do you build most?", ["Games", "Websites", "Mobile apps", "AI projects"]),
    ("When do you code best?", ["Early morning", "Afternoon", "Late at night"]),
]


def add(apps, schema_editor):
    Question = apps.get_model("polls", "Question")
    Choice = apps.get_model("polls", "Choice")
    for text, choices in POLLS:
        question = Question.objects.create(text=text)
        for choice in choices:
            Choice.objects.create(question=question, text=choice)


class Migration(migrations.Migration):
    dependencies = [("polls", "0001_initial")]
    operations = [migrations.RunPython(add, migrations.RunPython.noop)]
